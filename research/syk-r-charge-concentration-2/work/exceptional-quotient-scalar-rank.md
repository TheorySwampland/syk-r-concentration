# Scalar reconstruction on every moving exceptional quotient

Date: 2026-10-22. Author: Lacia research team. Status: complete theoretical deduction from the accepted injection seed and conormal-shadow bound; no independent review or new RC vanishing is claimed. No finite-parameter multiplication rank or instance enumeration was performed.

The coefficient-action rank can be bounded uniformly even on the exceptional critical quotients that remain in the [two-plane reduction](moving-quotient-star-exclusion.md). This removes a previous limitation of the generic coefficient-star theorem, whose degree-$q$ exactness hypothesis excluded precisely those quotients. The resulting lower bound grows exponentially with $q$. It excludes every moving two-plane defect whose quotient cohomology dimension is below an explicit threshold, but it does not yet control the higher-dimensional quotient strata.

## Fixed coefficient statement

Let $q$ be odd, let $T$ have dimension $3q+1$, and let $\beta\in\Lambda^qT$. Choose an integer $r\ge1$ with $q\ge2r$, and put
\[
k=q-1-r,\qquad u=2q+r+2,\qquad
R_r=\binom{q+r+2}{r}.
\tag{1}
\]
Assume:

* Multiplication by $\beta$ is injective in degree $q-1$.
* For at least one line $L\subset T$, multiplication by $\beta\bmod L$ is injective in degree $q-1$; equivalently, this holds for a general line.
* For a general $k$-plane $A\subset T$, multiplication by $\beta_A=\beta\bmod A$ is injective in degree $2r$.

Then every $h\in\Lambda^qT\setminus\mathbb C\beta$ satisfies
\[
\boxed{\quad
\operatorname{rank}\left(
\Lambda^{q-1}T\longrightarrow
\Lambda^{2q-1}T/\beta\Lambda^{q-1}T,
\quad \gamma\longmapsto h\gamma
\right)\ge R_r.
\quad}
\tag{2}
\]
In particular, this holds for every nonzero class $[h]\in H_\beta^q$, with the same rank when the target is restricted to $H_\beta^{2q-1}$. No genericity of $\beta$, and no vanishing of $H_\beta^q$, is assumed in this fixed coefficient statement.

### Scalar reconstruction

The [monomial reconstruction proof](monomial-star-reconstruction.md) extends to correction degree zero. Explicitly, if $U$ has dimension $u\ge3r$, $K\subset\Lambda^rU$ has codimension
\[
c<\binom{u-2r}{r},
\tag{3}
\]
and $F:K\to\Lambda^rU$ satisfies
\[
\eta F(\theta)=(-1)^r\theta F(\eta)
\qquad(\eta,\theta\in K),
\tag{4}
\]
then $F$ is a scalar multiple of the identity on $K$.

For completeness, in the monomial case the support argument first forces $F(e_I)$ to be a multiple of $e_I$: any other degree-$r$ support $J$ misses an element $x\in I$, and more than $c$ possible degree-$r$ supports avoid $J\cup\{x\}$. A present avoiding support detects and kills the offending coefficient in (4). The graph of present degree-$r$ supports joined when disjoint is connected, because any two have more than $c$ potential common neighbors by (3). Equation (4) therefore makes all the diagonal scalars equal. A diagonal one-parameter degeneration takes an arbitrary $K$ to a monomial subspace. Upper semicontinuity of the compatibility kernel gives dimension at most one, while the identity map supplies dimension one. This proves the assertion for every $K$.

### Actual primitive

Suppose the rank in (2) is $\rho<R_r$. Its kernel is the division domain
\[
D=\{\gamma\in\Lambda^{q-1}T:h\gamma\in\beta\Lambda^{q-1}T\}.
\]
The degree-$(q-1)$ injection gives a unique linear primitive
\[
P:D\longrightarrow\Lambda^{q-1}T,
\qquad \beta P(\gamma)=h\gamma.
\tag{5}
\]

For $A\in X=\operatorname{Gr}(k,T)$, choose $a_A\in\det A\setminus\{0\}$ and set
\[
K_A=\{\eta\in\Lambda^r(T/A):a_A\eta\in D\}.
\tag{6}
\]
Then $\operatorname{codim}K_A\le\rho$. Let $\mathcal G\subset\mathbb P(T)$ be the nonempty open set of good quotient lines. A general support $A$ has a dense open set of lines in $\mathcal G$. For such a line $\mathbb Cv\subset A$, reduction of (5) modulo $v$ gives
\[
(\beta\bmod v)(P(a_A\eta)\bmod v)=0.
\]
The good-line injection implies that $P(a_A\eta)$ is divisible by $v$. Divisibility is closed in $v$, so this holds for every $v\in A$. The primitive is therefore divisible by $a_A$. Hence, at a general support, there is a unique map
\[
F_A:K_A\longrightarrow\Lambda^r(T/A),
\qquad P(a_A\eta)=a_AF_A(\eta).
\tag{7}
\]
Since $h$ and $\beta$ have the same odd degree, moving either past $a_A$ contributes the same sign. Equation (5) consequently becomes
\[
\beta_AF_A(\eta)=h_A\eta.
\tag{8}
\]

At a general support $A$, compare (8) for $\eta$ and $\theta$. It gives
\[
\beta_A\bigl(\eta F_A(\theta)-(-1)^r\theta F_A(\eta)\bigr)=0.
\tag{9}
\]
The bracket has degree $2r$, so the third hypothesis makes it zero. Moreover
\[
\rho<R_r=\binom{u-q}{r}
\le\binom{u-2r}{r}.
\tag{10}
\]
Scalar reconstruction yields $F_A=\lambda_A\operatorname{id}$.

### Global scalar

Equation (8) now says that $h_A-\lambda_A\beta_A$ annihilates $K_A$. A nonzero $q$-form on a $u$-dimensional space has multiplication rank at least $\binom{u-q}{r}=R_r$ on $\Lambda^r$: retain one nonzero coefficient and restrict inputs to its coordinate complement. Since $\operatorname{codim}K_A\le\rho<R_r$, this forces
\[
h_A=\lambda_A\beta_A
\tag{11}
\]
for a general $A$.

The section $\beta_A$ of $\Lambda^qQ$ over $X$ is nowhere zero, where $Q$ is the tautological quotient bundle. Indeed $\beta_A=0$ would imply $a_A\beta=0$, contradicting the injection in degree $k\le q-1$. Injection in degree $q-1$ implies injection in every smaller source degree by taking a nonzero exterior multiple.

The proportionality (11) extends to all of $X$: its obstruction is the regular section $h_A\wedge_{\Lambda^qQ}\beta_A$ of $\Lambda^2(\Lambda^qQ)$, which vanishes on a dense open. Because $\beta_A$ is nowhere zero, the scalar in (11) is therefore a global regular function on the projective connected Grassmannian. It is one constant $\lambda$. The projections of $h-\lambda\beta$ to every $T/A$ vanish, which implies $h=\lambda\beta$: a nonzero coefficient survives a quotient by a coordinate $k$-plane disjoint from its support. This contradiction proves (2).

## Uniform moving quotient

Let
\[
V=\mathbb C^{3q+3},\qquad q\ge11\text{ odd},\qquad
1\le r\le\left\lfloor\frac{q-1}{3}\right\rfloor.
\tag{12}
\]
There is one nonempty full coefficient open $\mathcal O\subset\Lambda^qV$ such that, for every $C\in\mathcal O$, every two-plane $U\subset V$, and every $h\notin\mathbb C(C\bmod U)$, the bound (2) holds with $T=V/U$ and $\beta=C\bmod U$. The finitely many admissible $r$ may all be imposed on one open.

The [uniform two-plane quotient gap](moving-quotient-star-exclusion.md#elimination-of-the-free-top-input) already gives degree-$(q-1)$ injection of every $\beta=C\bmod U$ for odd $q\ge5$. To obtain a good quotient line for every moving $U$, use the adjacent injection seed in dimension $3q-2$ and degree $q-1$. A fixed line quotient of $T$ has dimension $3q$, so its bad locus has codimension at least $\binom{q+2}{2}$ by the conormal-shadow bound. The closed locus of $\beta$ for which every line quotient is bad is contained in this fixed-line bad locus. Moving $U$ costs only $6q+2$, which is smaller than $\binom{q+2}{2}$ for $q\ge11$. The same incidence argument detailed below therefore supplies at least one, and hence a general, good quotient line for every moving $U$. Uniform injection on every three-plane quotient is unnecessary here.

It remains to obtain the general-support degree-$2r$ injection uniformly over $U$. The accepted small injection seed has dimension
\[
n_0=q+4r+1
\]
and degree $2r$. It lies in the accepted even RC range; equivalently it is the smaller seed used in [the unified star route](unified-star-route.md#source). The support quotient has dimension $u=2q+r+2$, so its excess over the seed is
\[
\Delta=q-3r+1\ge2.
\tag{13}
\]
The accepted [conormal-shadow bound](../../syk-r-charge-concentration/msg/universal-lower-gap-bootstrap.md#accepted-geometric-input) gives codimension at least
\[
\delta=\binom{q+\Delta}{q}
=\binom{2q-3r+1}{q}
\ge\binom{q+2}{2}
\tag{14}
\]
for failure of injection in degree $2r$ in dimension $u$.

Fix $U$. Let $\mathcal E_U$ be the set of $\beta\in\Lambda^q(V/U)$ for which every $k$-plane support $A\subset V/U$ gives a bad quotient. This is closed: it is the intersection over supports of their closed rank-drop inverse images. It is contained in the bad inverse image for any one fixed support, so $\operatorname{codim}\mathcal E_U\ge\delta$.

The incidence of $(C,U)$ with $C\bmod U\in\mathcal E_U$ is closed. Locally on the two-plane Grassmannian this follows from a trivialization of the quotient bundle and the preceding fixed vector-space description; equivalently its complement is the image of the open good-support locus under the smooth support-Grassmannian projection, hence is open. Its dimension is at most
\[
\dim\Lambda^qV+(6q+2)-\delta.
\tag{15}
\]
Because
\[
\binom{q+2}{2}>6q+2
\quad\Longleftrightarrow\quad q^2-9q-2>0,
\tag{16}
\]
the projection to the full coefficient space is a proper closed subset for $q\ge11$. Outside it, every moving $U$ has at least one good support, and therefore a general good support. There is no need to pay the dimension of the support Grassmannian: only existence of a good support for each $U$ is required.

Combining these opens proves the uniform assertion, including all exceptional $\beta$ with $H_\beta^q\ne0$.

## Incidence consequence

Fix the coefficient open above and a two-plane $U=\langle x,y\rangle$. Write
\[
C=\beta+xA+yB+xyD,
\qquad A,B\in\Lambda^{q-1}T,
\qquad T=V/U.
\]
The exact two-plane reduction identifies the cohomology classes represented in the ideal $(U)$ with the kernel of
\[
\kappa_{C,U}:H_\beta^q\oplus H_\beta^q
\longrightarrow H_\beta^{2q-1},
\qquad ([h],[d])\longmapsto[Ad-Bh].
\tag{17}
\]
Let $d_\beta=\dim H_\beta^q$. On a locally closed coefficient stratum with constant $d_\beta=d>0$, let $c_d$ denote its codimension in $\Lambda^qT$. It is at least one, because the accepted generic degree-$q$ exactness holds in dimension $3q+1$.

For a fixed nonzero projective pair $([h],[d])$, the equation in (17) imposes at least $R_r$ independent linear conditions on $(A,B)$, by applying (2) to either nonzero component. The pair space has dimension $2d-1$. Adding the moving two-plane cost $6q+2$ shows that the image of this incidence in the full coefficient space has codimension at least
\[
\boxed{\qquad c_d+R_r-2d-6q-1.\qquad}
\tag{18}
\]
All coefficient and cohomology ranks can be stratified into finitely many locally closed sets, so a strict dimension bound excludes the closure of their images on one full coefficient open.

Using $c_d\ge1$ alone gives the following necessary condition for any remaining nonzero two-plane class of a generic full $C$:
\[
\boxed{\qquad
\dim H_{C\bmod U}^q>
\left\lfloor\frac{R_r-6q-1}{2}\right\rfloor,
\qquad R_r=\binom{q+r+2}{r}.
\qquad}
\tag{19}
\]
The strongest bound here uses $r=\lfloor(q-1)/3\rfloor$. It applies to every class represented in $(U)$, without requiring the additional square-zero relation between the leading pair or its lower-input parametrization. For $r=2$ alone, the threshold in (19) is $\lfloor(q^2-5q+10)/4\rfloor$.

There is a stronger bound for pairs whose two cohomology classes are linearly dependent. Their projective parameter space is the Segre variety $\mathbb P(H_\beta^q)\times\mathbb P^1$, of dimension $d$, rather than $2d-1$. The same argument gives codimension at least $c_d+R_r-d-(6q+2)$. Thus generic full coefficients have no such pair whenever
\[
d\le R_r-6q-2.
\tag{20}
\]
By changing the basis of $U$ and subtracting an actual boundary, these are precisely the leading pairs whose lifted class has a representative divisible by a line in $U$.

For independent pairs satisfying $hd=0$, one may instead parameterize their two-dimensional span $L\subset H_\beta^q$. The zero-product condition is independent of the representatives because $\beta h=\beta d=0$. Over a fixed $L$, the projective ordered frame has dimension three. If $\mathcal Z_{d,s}$ is the locus of these planes whose coefficient evaluation has rank $s$, its sufficient exclusion condition is $c_d+s-\dim\mathcal Z_{d,s}-3>6q+2$. No bound on $\dim\mathcal Z_{d,s}$ sufficient for all high-$d$ strata is supplied here.

## Remaining obstruction

Equation (18) identifies the missing quantitative statement precisely. It would suffice to prove
\[
c_d+R_r>2d+6q+1
\tag{21}
\]
for every critical quotient stratum that survives the uniform lower-gap hypotheses, or to replace $2d-1$ by a sufficiently smaller dimension of the actual zero-product pair locus. No bound of this strength on the high-$d$ strata is established here.

The subsequent [restriction-core cap](restriction-core-quotient-cap.md) bounds every moving quotient by $d\le\tfrac12\binom{3q-1}{q}-1$ for odd $q\ge5$. Combining that cap with the [collective relation count](exceptional-quotient-collective-relation.md) removes every independent obstruction generated by Cartan contractions. The interval above (19) and below this new cap, with relations outside the contraction span, remains uncontrolled.

In particular the degree-$(q-1)$ coefficient-action rank in (2) is not automatically a rank bound for the degree-$q$ action entering the conormal space of a critical rank stratum. The [base-gap conormal reduction](base-gap-conormal-degree-obstruction.md) makes the degree issue explicit. Put $n=3q+1$ and
\[
G_\beta=
\frac{\operatorname{Ann}(\beta)^{q+2}}
{T\operatorname{Ann}(\beta)^{q+1}},
\qquad g_\beta=\dim G_\beta.
\tag{22}
\]
Exterior duality identifies the rank in (2) with $\dim(h\operatorname{Ann}(\beta)^{q+2})$. For each nonboundary cycle $h$, therefore,
\[
R_r\le
n\,\dim(h\operatorname{Ann}(\beta)^{q+1})+g_\beta.
\tag{23}
\]
The conormal space of a smooth critical rank stratum contains $h\operatorname{Ann}(\beta)^{q+1}$, so a bound $R_r>2n^2+g_\beta$ would force that stratum to have codimension greater than the moving two-plane cost $2n$. However,
\[
G_\beta^*\cong
\operatorname{soc}(\Lambda T/(\beta))_{2q-1},
\tag{24}
\]
and no sufficiently small bound on this socle is available. Equation (24) follows by dualizing the multiplication maps defining the socle: under the top exterior pairing, the dual of $(\Lambda T/(\beta))_j$ is $\operatorname{Ann}(\beta)^{n-j}$. Thus the unproved step is an actual adjacent-degree generation statement, not a consequence of the lower quotient gaps already used. The present result narrows the moving obstruction to large critical-quotient cohomology; it does not prove that all such obstructions are absent.
