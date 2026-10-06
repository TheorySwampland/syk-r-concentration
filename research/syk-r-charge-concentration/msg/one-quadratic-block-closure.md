# Exact block closure and the limit of a shared auxiliary line

Date: 2026-10-06. Author: `/root/upstream_map`. Status: analytic mechanism and scope note, frozen for a fresh whole-source review. The parent requested a uniform interpretation of the finite auxiliary constructions and a possible reduction to lower interaction order. The author and `/root/upstream_map/linear_auxiliary_scope` derived and checked the block criterion, the two-block construction, and the obstruction to repeating a common auxiliary factor. The parent and `/root/novel_bridge` supplied the original septic length-two specialization. These participants are contributors, not fresh reviewers. No rank search, certificate replay, immutable input edit, or modification of an earlier frozen source was made.

## Exact finite block condition

Let $q=2h+3\ge3$ and assume an actual strong full-depth pair $(D,L)$ exists at this interaction order. For $s$ auxiliary variables, the reviewed uniform support theorem reduces the desired ambient GCW to the actual smaller form

$$
C'=\sum_{k=0}^h\omega^k\eta_{q-2k}
\quad\text{on }W_{2h}\oplus X_s,
$$

where $\omega$ is symplectic and the $\eta$ are actual forms on $X$. Put

$$
e=\left\lceil\frac s2\right\rceil-h-1,
\qquad
R_r=\mathbb C[t]/(t^r),\quad |t|=2,
\qquad
\delta_r=\sum_{0\le k<r}t^k\eta_{q-2k}.
$$

The precise necessary and sufficient lower condition is

$$
\boxed{H^a(R_r\otimes\Lambda X,\delta_r)=0
\quad\text{for all }a<e+r-1,\quad 1\le r\le h+1.}
\tag{1}
$$

Negative auxiliary exterior degrees are zero. Each primitive symplectic string of length $r$ begins at degree $h-r+1$. The required smaller-model lower endpoint is $\lceil s/2\rceil-1$, so subtracting the start gives exactly $e+r-1$. All primitive types have positive multiplicity. Duality of the actual smaller exterior complex supplies the corresponding upper bound. Thus (1) is an equivalence, including at odd auxiliary dimension when the required smaller statement is strongness.

For each $r$, condition (1) is a finite collection of cohomology vanishings in a finite complex with polynomial entries in the common coefficient space

$$
\mathcal P=\bigoplus_{k=0}^h\Lambda^{q-2k}X.
$$

It is therefore open. Consequently, separate actual witnesses for each individual $r$ suffice: if each block open is nonempty, their finite intersection in the irreducible space $\mathcal P$ is nonempty. One need not impose all specializations used to witness separate opens on the final tuple. This is an exact conditional closure criterion, not a proof that every required open is nonempty.

## A strong seed gives the first two blocks

Let $q=2h+3\ge5$, and suppose an actual $q$-form $\sigma$ on $U$ is strong with bottom $d$:

$$
\dim U=2d+q-2,
\qquad \operatorname{supp}H_\sigma\subseteq[d,d+q-2].
$$

Suppose an actual even coefficient $E\in\Lambda^{q-3}U$ acts injectively on the bottom,

$$
E:H_\sigma^d\hookrightarrow H_\sigma^{d+q-3}.
\tag{2}
$$

In particular $E=u^h$ is available when a quadratic $u$ has the corresponding bottom power injection; full depth $h$ supplies it. Set

$$
X=U\oplus\mathbb Cy,
\qquad
\eta_q=\sigma,
\qquad
\eta_{q-2}=yE.
\tag{3}
$$

Here $s=2d+q-1$ is even and the parameter $e$ in (1) equals $d$. The length-one complex is just $\sigma$ with a spectator, so its cohomology begins at degree $d$. It satisfies the $r=1$ condition.

For $r=2$, write the differential as $\sigma+ytE$ on

$$
(\Lambda U\otimes R_2)\otimes\Lambda(y).
$$

This is an ordinary one-variable cone. Equivalently, transfer from $\sigma$ is exactly first order because any two perturbing insertions contain $y^2=0$. Its cohomology is computed by

$$
H_\sigma\otimes R_2\otimes\Lambda(y),
\qquad d=yt\,\mu_E,
$$

with the usual common old-parity sign. This model begins in degree $d$. Its degree-$d$ source is $H_\sigma^d$, and its differential is injective by (2). There is no incoming model degree. Hence the cohomology vanishes through degree $d$, precisely the $r=2$ condition.

This argument works also when $d\ge q$. In that range lower chain multiplication need not be injective: exactness modulo actual incoming boundaries is what enters the cone. Replacing cohomology by a zero-kernel assertion would be incorrect.

The construction is the familiar three-auxiliary extension of a strong seed, expressed in the length-two primitive block. Realizing $t$ as the product of two physical new variables gives $\sigma+abyE$. Its premise is a strong seed and a coefficient action at the same interaction order $q$. It is not a reduction from ordinary concentration at order $q-2$.

## A uniform bounded construction from the lower-degree coefficient

There is a second, genuinely uniform way to make the length-two open nonempty in a bounded range. Let $q=2h+3\ge7$, let $s=2k$ be even with

$$
q+1\le s\le2q,
\qquad a=k-h-1.
$$

Then $1\le a\le h+2<q-2$. Fix a symplectic quadratic $\lambda$ on $X$, choose $B\in\Lambda^{q-2}X$, and set

$$
\eta_{q-2}=B,
\qquad \eta_q=\lambda B.
\tag{4}
$$

The maximal required length-two map is

$$
(\alpha,\beta)\longmapsto
(\lambda B\alpha,\ B\alpha+\lambda B\beta),
\quad
(\alpha,\beta)\in\Lambda^aX\oplus\Lambda^{a-2}X.
\tag{5}
$$

The accepted generic injection theorem supplies a nonempty open with $B:\Lambda^aX\to\Lambda^{a+q-2}X$ injective, since

$$
s=(q-2)+2a+1,\qquad a<q-2.
$$

For $a\ge2$, it also supplies generic $(q+2)$-form injection on $\Lambda^{a-2}X$, at the same exact dimension cutoff. Ordinary symplectic Lefschetz makes

$$
\lambda^2:\Lambda^{q-2}X\longrightarrow\Lambda^{q+2}X
$$

surjective because $k\le q$. Thus the condition that $B\lambda^2$ have the required injection is a nonempty open in the same $B$-space. It intersects the preceding injection open. For a pair in the kernel of (5), the second row then gives $\alpha=-\lambda\beta$, and the first gives $B\lambda^2\beta=0$. Hence both inputs vanish. For $a=1$, the $\beta$ source is absent and the injection by $B$ alone suffices.

Multiplying a nonzero lower-degree kernel by a suitable auxiliary monomial would give a nonzero kernel in degree $a$, so maximal-degree injectivity implies every smaller required injection. There is no incoming differential in these degrees because $a<q$. This proves the complete length-two condition (1). The length-one condition is independently nonempty by the same short generic injection theorem for a $q$-form in degree $a-1$; the two full coefficient opens may then be intersected.

This bounded construction uses actual coefficients of degree $q-2$, symplectic multiplication, and the accepted short injection theorem. It does not establish the higher blocks or extend the surjectivity assertion past $s=2q$.

## A common auxiliary line cannot iterate the two-block repair

Keep the strong old coefficient $\sigma$ on $U$, with $H_\sigma^d\ne0$, and consider any length $r\ge3$. Suppose all new terms share the single auxiliary variable $y$:

$$
\delta_r=\sigma+yP
\quad\text{on}\quad
(\Lambda U\otimes R_r)\otimes\Lambda(y),
$$

where $P$ is any homogeneous even multiplication operator of total degree $q-1$. Its coefficients may be independent actual even forms on $U$; no polynomial dependence on one old quadratic is assumed. A constant term in $t$ is allowed.

The cohomology of $A=(\Lambda U\otimes R_r,\sigma)$ is $H_\sigma\otimes R_r$ and begins in degree $d$. The literal cone sequence includes

$$
H_A^{d+1-q}\xrightarrow{P}H_A^d
\longrightarrow H^{d+1}(A\otimes\Lambda(y),\sigma+yP).
$$

The first group is zero, while $H_A^d=H_\sigma^d$. Therefore

$$
\boxed{yH_\sigma^d\hookrightarrow H^{d+1}(\delta_r).}
\tag{6}
$$

For the same auxiliary dimension $s=2d+q-1$, condition (1) demands a lower endpoint $d+r-1$. When $r\ge3$, the surviving degree $d+1$ lies below that endpoint. Thus no choice of the common-line coefficients closes the next block. This remains true when $d\ge q$ and does not rely on an unproved claim about several commuting operators: it is the ordinary cone sequence itself.

The restriction is to this shared-line construction. Coefficients with independent auxiliary support can escape it, as the separately reviewed finite higher-block constructions already demonstrate.

## An even common factor does not give a uniform interaction reduction

Another natural attempt is to set an actual $q$-form equal to $Q\beta$, where $Q$ is quadratic and $0\ne\beta$ has odd degree $q-2$. Then

$$
(Q\beta)\beta=Q\beta^2=0.
$$

Since $q-2<q$, there is no incoming differential in degree $q-2$. Thus $\beta$ is a nonzero cohomology class there. Whenever $N\ge3q-3$, the required GCW lower endpoint is strictly larger than $q-2$, so every such common-factor coefficient fails GCW. This includes choices where $\beta$ already satisfies ordinary RC at interaction $q-2$.

This does not prove that lower-interaction results can never help. It proves that the direct factor construction cannot provide a uniform reduction, while (4)–(5) explain why it remains useful inside a bounded injection range.

The unresolved uniform input is now explicit: for each required length $r\ge3$, one needs a nonempty actual coefficient open satisfying its cohomological condition (1), with all incoming boundaries retained. Known ordinary RC at $q-2$ does not by itself calculate those mixed maps, and no reduction of their existence to that conjecture has been proved here. The two rigorous repair mechanisms above close the first two blocks; the factor and shared-line arguments explain why their immediate repetitions do not prove universal closure.

## Frozen dependency

* `msg/odd-q-quadratic-model-reduction.md`, SHA-256 `28eb6b1a38edaa731a6d394b750092c52808e871c9893530442a2eb29a1852ef`, and its complete fresh review `msg/odd-q-quadratic-model-reduction-review.md`, SHA-256 `52778100885d8d80b34d4eb13d9c086377908e3d1355f190b2e57be1a6a7f7c0`: exact uniform support reduction and positive paired string types.
* `msg/nonic-seed-bridge.md`, SHA-256 `fd207ae3738bd8689e733fb288843db4ec14a0b5f6f3b70066a72fab21a41a81`, and its complete fresh review, SHA-256 `077a3493dfa66cfd12862235db7673b1015f5aa296c83285621d1df8f89c1800`: exact cohomology model and tensor-sign convention.
* `input/upstream/work/exterior-product-density-rank-stratum-injectivity.md`, SHA-256 `69daf43fd15a18a1dce931e3f44ec6dc539b24d35b70f3a73223d0b674f25079`, and its complete review `exterior-product-density-compressed-independent-review.md`, SHA-256 `1910472578f594369c81da1a3ac3a58092cbe663acc215e50058ceee8b00a58b`: uniform actual injection below the coefficient degree.

The recent septic length-two construction motivated (3), but the cone proof here is complete and does not import its later product-rank certificate or concentration assembly. Fresh uninvolved whole-source review is required before promoting the block criterion or its stated construction and obstruction scope.
