# Center of a cohomology Lefschetz string

Date: 2026-10-23. Author: Lacia research team. Status: consequence of the new symplectic injection theorem, awaiting independent review. The unit entry was read in full. No finite exterior instance, enumeration, or numerical rank calculation was used.

The [symplectic injection theorem](symplectic-almost-lefschetz.md) constrains the entire graded Jordan decomposition of symplectic multiplication on the actual principal cohomology. All its strings have centers at the middle degree or one degree to either side. The remaining column defect is therefore a specified type of string, rather than an arbitrary kernel of the shared symplectic factor.

## Three possible centers

Let $q\ge5$ be odd, put $m=3q-1$ and $n=m/2$, and let $\beta\in\Lambda^qW$ belong to the common nonempty coefficient open of the symplectic theorem and the accepted lower gap. Thus

$$
H_\beta^p=0\quad(p<q),\qquad
L^{n-1-p}:H_\beta^p\longrightarrow H_\beta^{m-2-p}
\text{ is injective}\quad(q\le p\le n-2)
\tag{1}
$$

for every symplectic form $\omega$, where $L=\omega\wedge-$. Top-wedge duality also gives $H_\beta^p=0$ for $p>m-q=2q-1$.

A graded Jordan string $[a,b]$ means a cyclic $\mathbb C[L]$ summand with one basis vector in each degree $a,a+2,\ldots,b$, where $L$ has degree two. Its length is $(b-a)/2+1$. Every finite graded nilpotent module decomposes into such strings, with a uniquely determined multiset of endpoints.

**Theorem.** Every graded Jordan string of $L$ on $H_\beta$ satisfies

$$
\boxed{\qquad m-2\le a+b\le m+2.\qquad}
\tag{2}
$$

Equivalently, its center is one of $n-1,n,n+1$. The multiset of strings is invariant under

$$
[a,b]\longmapsto[m-b,m-a],
\tag{3}
$$

so strings centered at $n-1$ and $n+1$ occur in matching reflected pairs.

To prove the lower bound, suppose a string has $a+b<m-2$. Since $a$ and $b$ have the same parity, $a+b\le m-4$, and hence $a\le n-2$. Its first degree is at least $q$. Its initial vector is killed by $L^{n-1-a}$ because the proposed target degree $m-2-a$ exceeds $b$, contradicting (1).

For the upper bound, the perfect cohomology pairing

$$
H_\beta^p\otimes H_\beta^{m-p}\longrightarrow\det W
$$

is compatible with $L$: the two-form has even degree, so it can be moved between the paired factors without a sign. Thus the graded module is isomorphic to its degree-$m$ reflected dual. The dual of a string $[a,b]$ is $[m-b,m-a]$, proving (3). Applying the lower bound to that reflected string gives $a+b\le m+2$.

This argument holds for every symplectic form on the same generic coefficient open. It does not assert that the multiplicities of the three centers are independent of the symplectic form.

## Exact middle defect

For $q\le p<n$, consider the actual middle map

$$
T_p(L)=L^{n-p}:H_\beta^p\longrightarrow H_\beta^{m-p}.
\tag{4}
$$

Its source and target have equal dimension by duality. Under (2), its kernel has the exact string description

$$
\boxed{\quad
\dim\ker T_p(L)
=\#\{\text{strings }[p,m-2-p]\},
\quad}
\tag{5}
$$

with multiplicities counted. Indeed, a string centered at $n$ or $n+1$ that contains degree $p$ also contains degree $m-p$. A string centered at $n-1$ has upper endpoint $m-2-a$. It contains $p$ but not $m-p$ exactly when $p<a+2$. The parity and containment conditions force $p=a$. No other string contributes a kernel vector.

When $q\le p\le n-2$, (1) gives the canonical injection

$$
L^{n-1-p}:\ker T_p(L)
\hookrightarrow
\ker\left[L:H_\beta^{m-2-p}\to H_\beta^{m-p}\right].
\tag{6}
$$

For $p=n-1$ the same statement holds with $L^0$. This identifies the defect with those last vectors of the lower-centered strings which come from their initial degree $p$. The entire last-vector kernel on the right can be larger.

For the [four-variable column problem](four-variable-cubic-extension.md), set $p=q+1$ and $s=(q-3)/2$. Its map is $L^s$. The only possible defective strings are

$$
\boxed{\qquad [q+1,2q-4],\quad\text{of length }s,\qquad}
\tag{7}
$$

paired by (3) with strings $[q+3,2q-2]$ of the same length. When $q\ge7$, the preceding power $L^{s-1}$ is injective by the new theorem. For $q=5$, that preceding power is the identity and (7) is a length-one string. Thus the same string description applies throughout odd $q\ge5$.

No theorem here removes the strings in (7). Their absence would give injectivity of the single column map, but the separate four-term row condition would still remain.

## Actual primitive model

The same defect has an exact exterior description. Fix $D=\omega^s$. Ambient Hard Lefschetz gives an isomorphism

$$
D:\Lambda^{q+1}W\xrightarrow{\ \sim\ }\Lambda^{2q-2}W.
$$

On $B=\Lambda^{q-2}W$, define the symmetric quadratic operator

$$
S_\beta:B\longrightarrow\Lambda^{2q+1}W,
\qquad S_\beta(b)=\beta D^{-1}(\beta b).
\tag{8}
$$

Symmetry refers to the top-wedge pairing identifying the target with $B^*$. One way to see it is to pull back the symmetric pairing $G(x,y)=\operatorname{top}(D^{-1}x\,y)$ on $\Lambda^{2q-2}W$ along $b\mapsto\beta b$; the resulting sign is constant. The lower gap makes multiplication by $\beta$ injective on $B$ and gives the exact identification

$$
\boxed{\qquad
\ker T_{q+1}(L)\cong\ker S_\beta/(DW).
\qquad}
\tag{9}
$$

Indeed, $b$ maps to the cycle $a=D^{-1}(\beta b)$ if and only if $S_\beta b=0$. It gives a boundary $a=\beta v$ exactly when $\beta b=D\beta v$, or $b=Dv$, using injectivity of $\beta$ on degree $q-2$. Every class in the column kernel admits this unique primitive parameterization. In particular $DW\subseteq\ker S_\beta$ is the fixed forced kernel, and has dimension $m$.

There is an exact coefficient invariance:

$$
\boxed{\qquad S_{\beta+D\gamma}=S_\beta
\qquad(\gamma\in\Lambda^3W).\qquad}
\tag{10}
$$

For any $b$, $D^{-1}(D\gamma b)=\gamma b$ is in the correct source degree $q+1$. Expanding (8) after the change gives the cross terms $\beta\gamma b+\gamma\beta b=0$ and the term $D\gamma^2b=0$, since both $\beta$ and $\gamma$ have odd degree. Thus the remaining quadratic operator depends only on the coefficient class in $\Lambda^qW/(D\Lambda^3W)$. Equation (10) is an ambient identity, even when the changed coefficient leaves the lower-gap open; the cohomological interpretation (9) uses that open.

The column problem is therefore equivalent to minimal corank $m$ of this particular quadratic operator for a suitable coefficient, not to generic rank of an arbitrary symmetric matrix. Neither (2) nor (10) proves that minimal corank.

## Variation of the symplectic form

There is one further constraint on a persistent middle defect. Fix $\beta$, and choose $\omega$ in the nonempty open where the rank of (4), as a function of the symplectic form, is maximal. Let $K_p=\ker T_p(L)$. For any cycle representatives $a,b$ of classes in $K_p$,

$$
\boxed{\qquad
\omega^{n-p-1}ab=0
\quad\text{in }\Lambda^{m-2}W.
\qquad}
\tag{11}
$$

Extend the two kernel classes locally along the constant-rank symplectic open and differentiate their middle pairing in an arbitrary direction $\eta\in\Lambda^2W$. The terms differentiating the classes vanish because both classes lie in the radical. The remaining term is

$$
(n-p)\operatorname{top}\bigl(\eta\omega^{n-p-1}ab\bigr)=0.
$$

The perfect pairing between $\Lambda^2W$ and $\Lambda^{m-2}W$ proves (11). The product is independent of the cycle representatives: a boundary change introduces a factor $\beta$, which annihilates the other cycle. The same argument works for the alternating middle pairing in odd source degree; it does not require $p$ even.

For the column degree, (11) reads $\omega^{s-1}K_{q+1}K_{q+1}=0$ in the literal exterior algebra. It is a necessary constraint on the persistent strings in (7), not a claim that their unweighted pairwise products vanish. A sufficient restriction excluding those strings, or jointly eliminating their kernels with four actual multipliers, is still missing.

## Variation of the coefficient

There is a complementary literal identity on the primitive parameters. Fix $\omega$ and choose $\beta$ in the nonempty open where the rank of $S_\beta$ is maximal, intersected with the lower-gap open. For $b,b'\in\ker S_\beta$, put

$$
a=D^{-1}(\beta b),\qquad a'=D^{-1}(\beta b').
$$

Then

$$
\boxed{\qquad ba'+b'a=0\quad\text{in }\Lambda^{2q-1}W.
\qquad}
\tag{12}
$$

In particular $ba=0$. To prove this, extend $b,b'$ locally as kernel sections over the constant-rank coefficient open. Up to a constant sign, the symmetric pairing of $S_\beta$ is

$$
G(\beta b,\beta b'),\qquad
G(x,y)=\operatorname{top}(D^{-1}x\,y).
$$

Differentiate in an arbitrary coefficient direction $\zeta\in\Lambda^qW$. The terms differentiating the two kernel sections vanish because those sections belong to the radical. Symmetry of $G$ makes the remaining expression

$$
\operatorname{top}\bigl(\zeta(ba'+b'a)\bigr)=0.
$$

The perfect exterior pairing in complementary degrees $q$ and $2q-1$ proves (12). This includes the fixed forced kernel $b=Dv$, and does not remove any extra kernel dimension by itself. Together with (11), it constrains both coefficient and multiplier variations of the same actual middle defect.
