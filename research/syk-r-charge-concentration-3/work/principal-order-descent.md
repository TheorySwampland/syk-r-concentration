# Complete normal-order descent in the odd principal quotient

Date: 2026-10-28. Status: this note gives a complete all-parameter elimination of the remaining pure critical universal endomorphism. The proof is new and has not received a separate independent review. It does not identify a general pencil kernel with a coefficient-linear universal endomorphism, and therefore does not by itself prove universal RC.

The argument starts from the accepted [exact shared-response classification](shared-response-classification.md) and uses the actual first odd coefficient throughout. It removes the entire normal-order filtration, whose length grows with the interaction order. It does not replace that space by a fixed-order operator family, or assume that a projected multiplication-rank locus is unchanged.

## Statement

Put

$$
p=2s\ge4,\qquad N=3p+2,\qquad E=\Lambda W,
\qquad D=\omega^s,
$$

where $\omega$ is symplectic. Write

$$
V=E_p/\mathbb CD,\qquad T=E_{2p}/DE_p,
\qquad H=\binom{2p+2}{p}.
$$

For a normal-order extension, use the convention

$$
\mathfrak N_j(\gamma\otimes\eta)(\theta)
=(\iota_\eta\theta)\wedge\gamma,
\qquad \gamma\in E_j,\quad \eta\in E_j^*.
$$

Let $F_j=\operatorname{im}\mathfrak N_j\subset\operatorname{End}(E_p)$, and set $F_{-1}=0$. The accepted classification says that every endomorphism satisfying the decomposable diagonal constraints has a unique raw representative

$$
O\in F_{p-1},\qquad O(D)\in\mathbb CD.
\tag{1}
$$

**Theorem.** There is a nonempty Zariski-open subset of $a\in E_{p+1}$ such that every operator in (1) satisfying

$$
\theta O(\theta)\in DE_p+aE_{p-1}
\qquad\text{for every }\theta\in E_p
\tag{2}
$$

is zero.

Consequently the pure critical principal-image space in [mixed-response-reduction.md](mixed-response-reduction.md) vanishes on one actual generic base open. Together with that reduction, the full coefficient-linear universal-response kernel vanishes, with arbitrary dependence of its operator on the actual base.

The proof is a finite descending sequence

$$
F_{p-1}\longrightarrow F_{p-3}\longrightarrow\cdots
\longrightarrow F_1\longrightarrow F_{-1}=0.
\tag{3}
$$

At each step, the available operator order forces the response into a smaller fixed carrier space than the full sum of two principal carrier images. The actual odd-channel incidence theorem excludes its intersection with $aE_{p-1}$. A separate Lefschetz endpoint argument excludes its intersection with $DE_p$.

## Actual odd-channel avoidance

The [actual projected source incidence argument](carrier-source-incidence.md) applies to any fixed subspace $Q\subset T$, not only to a complete carrier sum. Its [first-channel refinement](low-overlap-carrier.md#sharper-profile-in-the-remaining-odd-channel) gives the following statement.

For a fixed $Q$ of dimension $v$, there is a nonempty open in the actual coefficient space $E_{p+1}$ such that any nonzero source $z\in E_{p-1}$ with $[az]\in Q$ would satisfy

$$
r(z):=\operatorname{rank}\bigl[E_{p+1}\longrightarrow T,
\ b\longmapsto[bz]\bigr]
<\frac{33}{25}v.
\tag{4}
$$

The exact whole-source minimum from [base-extraction-rank.md](base-extraction-rank.md) is

$$
r(z)\ge R_{\min}:=
\binom{2p+3}{p+1}-(2p+3)>2H
\qquad(z\ne0).
\tag{5}
$$

It follows that

$$
\boxed{\dim Q\le\frac54H
\quad\Longrightarrow\quad
E_{p-1}\xrightarrow{\ a\ }T/Q
\text{ is injective for generic actual }a.}
\tag{6}
$$

Indeed, (4) would give $r(z)<33H/20<2H$, contradicting (5). The source in this statement is the entire $E_{p-1}$. No decomposability, support, or source-rank restriction is used.

For clarity, the incidence estimate behind (4) uses the original actual channel metrics $G_Z=I$, $G_{E_{p+1}}\le\alpha_1I$, $G_T=\beta_1I$, with $\alpha_1<1/4$ and $\beta_1\le2/11$. On a conic source stratum with projected evaluation rank $\rho$, its affine dimension is at most $(\alpha_1+\beta_1)\rho+\beta_1v$. Projective source incidence therefore excludes every stratum with $\rho\ge8v/25$, since

$$
\frac{\beta_1}{1-\alpha_1-\beta_1}<\frac8{25}.
$$

For a remaining source, $r\le\rho+v<33v/25$. Thus (6) retains the same exterior coefficient tensor and the same quotient by $D$.

## The response space forced by one operator order

Fix an odd integer $m$ with $1\le m\le p-1$, and put

$$
t=p-m,\qquad c=t-1=p-m-1,\qquad d=m+1.
\tag{7}
$$

Both $c$ and $d$ are even. Let $\alpha,\beta\in E_p$ be decomposable forms whose supports meet in a $c$-plane $C$. Write

$$
\alpha=\rho A,\qquad \beta=\rho B,
\qquad \rho\in\Lambda^cC,
$$

where $A$ and $B$ are decomposable $d$-forms on complementary $d$-planes in a $2d$-space $K$. Let $X$ be any complement to $C\oplus K$ in $W$.

Define the raw response carrier

$$
Q_m^{\rm raw}(\alpha,\beta)
=\rho\left(
\Lambda^{2d-1}K\,\Lambda^{t}X
\oplus
\Lambda^{2d}K\,\Lambda^{t-1}X
\right)\subset E_{2p}.
\tag{8}
$$

Equivalently it consists of forms divisible by $\rho$ and containing at least $2d-1$ factors from $K$. This definition is independent of the chosen complement $X$.

If $O\in F_t$, then its polarized response

$$
\mathcal R_O(\alpha,\beta)
=\alpha O(\beta)+\beta O(\alpha)
\tag{9}
$$

belongs to (8). To see this, expand a normal-order term with at most $t=c+1$ contractions on $\beta$. Unless every one of its $c$ common factors is removed, multiplication by $\alpha$ kills the term. At most one additional factor from its $d$-dimensional tail can be removed. A surviving term therefore contains all $d$ tail factors from $\alpha$ and at least $d-1$ tail factors from $\beta$. The other half of (9) has the same property.

Since

$$
\dim X=2p+1-m=2p+2-d,
$$

the raw dimension is

$$
\begin{aligned}
v_m
&=(2m+2)\binom{2p+1-m}{p-m}
+\binom{2p+1-m}{p-m-1}\\
&=2d\binom{2p+2-d}{p-d+1}
+\binom{2p+2-d}{p-d}.
\end{aligned}
\tag{10}
$$

This is always smaller than $5H/4$. An explicit comparison is

$$
\frac{v_m}{H}
=\frac{(p)_{d-1}\bigl((2d+1)p+3d+1\bigr)}{(2p+2)_d},
\tag{11}
$$

where $(u)_j$ denotes a falling factorial. The right side decreases with $d\ge2$: the ratio of successive expressions is

$$
\frac{p-d+1}{2p+2-d}
\frac{(2d+3)p+3d+4}{(2d+1)p+3d+1}<1,
$$

because the first factor is smaller than $1/2$ and the second is smaller than two. At $d=2$, it is

$$
\frac{p(5p+7)}{(2p+2)(2p+1)}<\frac54.
$$

Thus (6) applies to the actual image of (8) in $T$, for every fixed pair. This is a uniform scalar estimate in the closed dimension formula, not an exterior rank instance.

## A Lefschetz endpoint exclusion

We now prove that (8) also avoids $DE_p$ for a nonempty open family of carrier pairs.

Choose $C$ symplectic, and choose $K\subset C^\perp$ symplectic. Write

$$
W=C\mathbin{\perp}K\mathbin{\perp}X.
$$

The symplectic ranks of $K$ and $X$ are

$$
\operatorname{rank}_{\rm sp}K=d=m+1,
\qquad
n_X=p+\frac{1-m}{2}>s.
\tag{12}
$$

**Lemma.** With these choices,

$$
\boxed{Q_m^{\rm raw}(\alpha,\beta)\cap DE_p=0.}
\tag{13}
$$

Suppose $D\zeta$ lies in the carrier. For every $y\in C$, one has $D(y\zeta)=0$. The central Lefschetz map

$$
D:E_{p+1}\xrightarrow{\sim}E_{2p+1}
$$

therefore gives $y\zeta=0$ for all $y\in C$. Hence $\zeta=\rho\xi$ with $\xi\in\Lambda^d(K\oplus X)$. After factoring out $\rho$, the issue is whether

$$
(L_K+L_X)^s\xi
$$

can have $K$-degree at least $2d-1$. Here $L_K$ and $L_X$ are multiplication by the corresponding symplectic forms.

Decompose into tensor products of primitive Lefschetz strings. If the primitive degrees on $K$ and $X$ are $h$ and $k$, the string is modeled by

$$
\mathbb C[x,y]/(x^{A+1},y^{B+1}),
\qquad A=d-h,\quad B=n_X-k,
\tag{14}
$$

with $L_K=x$, $L_X=y$. A source in exterior degree $d$ has polynomial degree

$$
r=\frac{d-h-k}{2}=\frac{A-k}{2}.
\tag{15}
$$

The map $(x+y)^s$ is injective on the entire exterior source degree $d$, because $d+s<d+n_X$ by (12).

If $h\ge2$, the largest possible $K$-degree in that string is $2d-h\le2d-2$. Thus no nonzero image in such a string can satisfy the required carrier condition. If $h=0$ or $1$, only its top $K$ endpoint can occur. In that block the possible carrier image is the line

$$
\mathbb C x^Ay^b,
\qquad b=r+s-A,
\tag{16}
$$

provided $0\le b\le B$.

We show directly that (16) is not in the image of $(x+y)^s$ from degree $r$. Since $d\ge2$ and $h\le1$,

$$
A>r,\qquad B-b=n_X-s+r>r.
\tag{17}
$$

Put $i=r+1$ and $u=B-b$. Then $i\le\min(A,B)$ and $u\ge i$. There is a primitive polynomial

$$
P_i=\sum_{j=0}^i c_jx^jy^{i-j},\qquad c_0=1,
$$

whose coefficients are determined by

$$
c_{j+1}(j+1)(A-j)
+c_j(i-j)(B-i+j+1)=0.
\tag{18}
$$

All denominators in this recurrence are nonzero. Equation (18) says exactly that $P_i$ is killed by the Lefschetz lowering operator on the tensor product of the two strings. Its raising string therefore has length $A+B-2i$.

The vector

$$
G=(x+y)^{u-i}P_i
$$

is killed by $(x+y)^s$, since

$$
(u-i)+s=A+B-2i+1.
$$

Use the perfect pairing given by the coefficient of $x^Ay^B$. Multiplication by $x+y$ is self-adjoint for this pairing. Thus $G$ annihilates the degree-$r$ image of $(x+y)^s$. On the other hand, $G$ pairs with $x^Ay^b$ as the coefficient of $x^0y^u$ in $G$, which is $c_0=1$. This proves that (16) is not in that image.

Every primitive tensor block has now been excluded, proving (13). The proof retains every primitive component of the actual power $D$; it does not replace $D$ by a coordinate ideal or discard its mixed Lefschetz terms.

Pairs with symplectic common support $C$ and symplectic orthogonal tail sum $K$ form a nonempty Zariski-open subset of the irreducible variety of pairs of $p$-planes with intersection dimension $c$. In particular, this is a dense pair family, not a restriction to a special closed carrier orbit.

Throughout this carrier variation, $D$ and the proposed operator $O$ stay fixed. The nondegeneracy conditions are open conditions relative to the one fixed symplectic form $\omega$. No general linear change is applied to $D$.

## The raw pair test removes two complete operator orders

The accepted normal-order decomposition is

$$
F_t=\bigoplus_{j=0}^t\mathcal H_j,
$$

where each $\mathcal H_j$ is the single $\mathrm{GL}(W)$ constituent with highest weight $(1^j,0^{N-2j},-1^j)$. We need the following elementary consequence.

**Lemma.** For $t=c+1$ odd and $c$ even, the common kernel in $F_t$ of the raw tests (9), over all decomposable carrier pairs with common-support dimension $c$, is exactly

$$
\boxed{F_{c-1}=F_{t-2}.}
\tag{19}
$$

Every normal-order term of order smaller than $c$ leaves an uncontracted common factor, so it contributes zero to (9). Thus $F_{c-1}$ is in the kernel.

The pair family is $\mathrm{GL}(W)$-invariant, so its common kernel is a sum of the multiplicity-one constituents. It remains to detect $\mathcal H_c$ and $\mathcal H_{c+1}$.

For $\mathcal H_c$, take the rank-one normal tensor that contracts the common carrier $\rho$ and appends a decomposable $c$-form $\gamma$ supported outside the union of the two carrier supports. Its upper and lower supports are disjoint, so it is a highest tensor in $\mathcal H_c$. The two halves of (9) are equal and nonzero: their tail degrees are $d=p-c$, which is even, so they add to $2\rho AB\gamma$ up to the same fixed convention sign.

For $\mathcal H_{c+1}$, contract the common carrier and one extra factor from the $B$ tail, and append a decomposable $(c+1)$-form outside the carrier union. This kills $\alpha$ but gives a nonzero first half of (9). Again the tensor has disjoint upper and lower supports and lies in $\mathcal H_{c+1}$.

There are enough outside directions in both cases: the complement of the carrier union has dimension $p+c+2$. Thus both remaining constituents are detected. The argument also covers $c=0$, where $\mathcal H_0$ is the identity operator. This proves (19).

Since the tests are polynomial in the carrier pair, the same common kernel is obtained on the dense symplectic pair open from the previous section. As $F_t$ is finite-dimensional, a finite set of pairs from this open has common kernel exactly (19). This is a finite-dimensional spanning argument; it requires no finite exterior rank calculation or enumeration.

The use of $\mathrm{GL}(W)$ in (19) concerns only this raw, $D$-independent test family. Density transfers its common kernel to the fixed-$D$ symplectic open. It does not assert $\mathrm{GL}(W)$-invariance of the quotient by $D$.

## Descent on one actual coefficient open

For each odd $t=p-1,p-3,\ldots,1$, choose the finite carrier test family just described. For every chosen pair, apply (6) to the image of (8) in $T$. Intersect all resulting nonempty coefficient opens. There are only finitely many stages and finitely many chosen tests, so the result is one nonempty open in the actual $a$-space, independent of the proposed operator $O$.

Fix $a$ in this open. Suppose $O\in F_t$ satisfies (2). Polarization gives

$$
\mathcal R_O(\alpha,\beta)\in DE_p+aE_{p-1}
$$

for each chosen pair, while (8)--(9) give $\mathcal R_O(\alpha,\beta)\in Q_m^{\rm raw}$. Injectivity in (6) forces its odd principal source to be zero. Thus the raw response lies in $DE_p\cap Q_m^{\rm raw}$, which is zero by (13). The finite raw pair tests and (19) now force $O\in F_{t-2}$.

Starting from (1) and iterating proves (3), hence $O=0$. The raw representative is unique, so the corresponding endomorphism of $V$ is zero as well.

The chosen coefficient open permits arbitrary rational, algebraic, or polynomial dependence of the operator on the base: the conclusion is a pointwise assertion for every operator at every base in that open. The original full coefficient open from the mixed-response reduction may be intersected with its pullback, preserving the same actual four-coefficient base.

## Scope of the conclusion

This argument proves the entire remaining pure critical identity has no nonzero solution, and therefore eliminates the full coefficient-linear universal-$L$ space after the accepted mixed-response reduction. It is an alternative to the separate source-rank-gap route in [grassmannian-normal-gap.md](grassmannian-normal-gap.md); the proof here does not use that new rank-gap theorem.

The result applies to a pencil or global-section obstruction only after an exact argument produces such a coefficient-linear universal endomorphism. The accepted rank-one pencil-generator descent has that consequence under its stated vanishing hypothesis. A higher-rank pencil kernel or a general global section is not automatically such an endomorphism. No additional descent, full levelness, or universal RC conclusion is asserted here.

The new proof consists of the order-dependent response carrier, its exact small dimension, the Lefschetz endpoint exclusion, and the full filtration descent. It uses no finite $(q,N)$ matrix, parameter-instance enumeration, or numerical rank certificate.
