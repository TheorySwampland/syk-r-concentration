# High support incidence modulo the Jacobian image

Date: 2026-10-28. Status: complete general derivation, with independent review pending. The exact RC proposition remains unresolved. The unit [entry](../ENTRY.md) was reread in full. No finite parameter enumeration or numerical rank certificate is used.

The new result controls a cycle after arbitrary correction by the actual Jacobian image, rather than only its literal support. At the first wall and every odd $q\ge7$, a nonzero cohomology class cannot have, modulo that image, a representative in any second osculating cone of the Grassmannian. These cones contain factorless, full-support, square-zero forms. A general cone criterion also gives higher-osculation and common-factor bounds. The forced boundary space $CV$ is retained throughout.

## Input and notation

Let $q\ge3$ be odd, $V=\mathbb C^N$, and $E=\Lambda V$. Put $p=q+1$. A physical-degree-one exterior derivation is determined by an element of

$$
\mathfrak D=\operatorname{Hom}(V,\Lambda^2V).
$$

Let $\mathfrak E\simeq V$ be the Euler subspace, whose element $\Theta_v$ is defined by $\Theta_v(x)=vx$. Then $\Theta_v(C)=qvC$ and $C\Theta_v(C)=0$. Choose the contraction splitting

$$
\mathfrak D=\mathfrak E\oplus\mathfrak R,
\qquad
r=\dim\mathfrak R=\frac{N(N-2)(N+1)}2.
\tag{1}
$$

The [vector-field rigidity theorem](vector-field-rigidity.md) proves the following *uniform coefficient-fiber bound*, independently of whether its final incidence inequality holds: for every nonzero $\Theta\in\mathfrak R$,

$$
\operatorname{codim}_{\Lambda^qV}
\{C:C\Theta(C)=0\}\ge b,
\qquad
b=\min\left\{\binom{N-3}{q-1},\binom{N-q-1}{q}\right\},
\tag{2}
$$

provided $N\ge2q+1$. It follows there by proper highest-weight specialization, followed by the exact highest-weight equation $A^2=AB=0$. That established bound is used here without another independent review.

Write

$$
J_C=(\iota_\xi C:\xi\in V^*)\subset E.
$$

Its degree-$p$ piece is exactly $\{\Theta(C):\Theta\in\mathfrak D\}$. The general elementary coefficient-action bound is

$$
\operatorname{rank}(\beta\wedge-:\Lambda^qV\to\Lambda^{p+q}V)
\ge R:=\binom{N-p}{q}\qquad(0\ne\beta\in E_p).
\tag{3}
$$

In this setup $b\le R$, because the second binomial in (2) equals $R$.

## Affine perturbation of a homogeneous coefficient equation

**Lemma.** Let $F:A\to B$ be a homogeneous polynomial map of positive degree $d$, and let $L:A\to B$ have degree less than $d$. If the zero locus of $F$ in the affine space $A$ has codimension at least $b$, then the zero locus of $F+L$ has codimension at least $b$ as well.

**Proof.** Consider an irreducible component $Z$ of $\{F+L=0\}$ of positive dimension $e$. Its projective closure in $\mathbb P(A\oplus\mathbb C)$ is not contained in the hyperplane at infinity. Its intersection with that hyperplane has dimension $e-1$ and is contained in the projective zero locus of $F$. The latter has dimension at most $\dim A-b-1$. Hence $e\le\dim A-b$. Zero-dimensional components satisfy the same conclusion whenever $\dim A-b\ge0$, which is automatic if $F$ has a nonempty homogeneous zero locus. If $F^{-1}(0)=\{0\}$, the same argument excludes positive-dimensional components and gives the asserted bound. $\square$

Applying this with $F(C)=C\Theta(C)$ and $L(C)=C\beta$, equation (2) gives

$$
\boxed{
\operatorname{codim}_{\Lambda^qV}
\{C:C\Theta(C)+C\beta=0\}\ge b
\quad(0\ne\Theta\in\mathfrak R,\ \beta\in E_p).}
\tag{4}
$$

The vector $\beta$ is fixed for this fiber statement. It can vary afterwards in an incidence calculation. The actual equation remains quadratic-plus-linear in the same coefficient $C$.

## Cone avoidance after Jacobian correction

Let $X\subset E_p$ be a fixed closed algebraic cone, containing zero, of affine dimension at most $D$. No stability or irreducibility of $X$ is assumed.

**Theorem.** If

$$
\boxed{b\ge r+D,}
\tag{5}
$$

then on a nonempty Zariski-open subset of the full coefficient space,

$$
\boxed{
\operatorname{Ann}(C)_p\cap\bigl((J_C)_p+X\bigr)=CV.}
\tag{6}
$$

The exceptional coefficient locus has codimension at least $b-r-D+1$.

**Proof.** The pairs $(\Theta,\beta)\in\mathfrak R\times X$ form a cone. Projectivize its nonzero pairs, and consider the closed incidence defined by

$$
C\Theta(C)+C\beta=0.
\tag{7}
$$

Equation (7) is homogeneous of degree one in the pair, so it is well-defined on this projective parameter space. On the open stratum $\Theta\ne0$, the pair parameter has dimension at most $r+D-1$, and (4) bounds each coefficient fiber by $\dim\Lambda^qV-b$. Its image therefore has codimension at least $b-r-D+1$.

On the stratum $\Theta=0$, the nonzero parameter is $[\beta]\in\mathbb P(X)$. Equation (3) gives coefficient codimension at least $R$, so this incidence image has codimension at least $R-D+1$, which is larger than the previous bound because $R\ge b$. The whole incidence is projective over coefficient space; its image is closed. Under (5), this image is proper.

Now let $C$ avoid it and let a cycle have the form

$$
\alpha=\Theta(C)+\beta,
\qquad \Theta\in\mathfrak D,\quad\beta\in X.
$$

Decompose $\Theta=\Theta_v+\Theta'$ by (1), and subtract the boundary $qvC$. Then $\Theta'(C)+\beta$ is still a cycle. If $(\Theta',\beta)$ were nonzero, it would define a point of the excluded incidence. Hence $\Theta'=0$ and $\beta=0$, so $\alpha\in CV$. The opposite inclusion in (6) follows from $CV\subset(J_C)_p$ and $0\in X$. $\square$

This is stronger than combining ordinary cone avoidance with Jacobian rigidity separately. The correction $\Theta(C)$ and the putative low-complexity representative $\beta$ can depend on $C$ arbitrarily; both were included in the projective incidence.

Under (5), the inherited Jacobian injection identifies $H_C^p$ with a subspace of $(E/J_C)_p$. Let $\pi_C:E_p\to(E/J_C)_p$. Equation (6) says exactly

$$
\boxed{\pi_C(H_C^p)\cap\pi_C(X)=\{0\}.}
\tag{8}
$$

Here $\pi_C(H_C^p)$ denotes the image of cycle representatives. A representative in $X$ need not itself be a cycle. The theorem controls its class modulo $J_C$.

## First wall coefficient budget

Specialize to $N=3p$, $q=p-1$, with even $p\ge8$. Then

$$
r=\frac{3p(3p-2)(3p+1)}2,
\qquad b=R_p:=\binom{2p}{p-1}.
\tag{9}
$$

For the equality $b=R_p$, it remains only to compare the other binomial in (2). Vandermonde's identity gives

$$
\binom{3p-3}{p-2}
\ge\binom{2p}{p-2}+(p-3)\binom{2p}{p-3}.
$$

Dividing by $R_p$, the right side is at least one for $p\ge6$, because the numerator of the resulting difference is

$$
p^3-6p^2+8p-15
=(p-6)^3+12(p-6)^2+44(p-6)+33>0.
$$

Thus every cone with

$$
\dim X\le R_p-r
\tag{10}
$$

is avoided by every nonzero first-wall cohomology class even after Jacobian correction. This leaves a coefficient budget exponential in $p$, whereas $r$ is cubic.

## Osculating cone and a uniform full support family

For a $p$-plane $U\subset V$, let

$$
\mathcal O_k(U)=\Lambda^{p-k}U\wedge\Lambda^kV
\subset\Lambda^pV\qquad(0\le k\le p).
$$

It is the affine $k$th osculating space of the Plücker Grassmannian at $[\Lambda^pU]$: its forms have at least $p-k$ factors from $U$. Let $X_k$ be the union of these spaces as $U$ varies. This union is a closed cone, by the corresponding projective bundle over the Grassmannian. Its dimension satisfies

$$
\boxed{
\dim X_k\le2p^2+d_k,
\qquad d_k=\sum_{i=0}^k\binom pi\binom{2p}{i}.}
\tag{11}
$$

The fiber dimension is the sum in (11), obtained by splitting $V=U\oplus W$ with $\dim W=2p$. The term $2p^2$ is the dimension of $\operatorname{Gr}(p,3p)$.

For $k=2$, equations (9)--(11) give the exact convenient upper bound

$$
r+\dim X_2
\le r+2p^2+1+2p^2+\binom p2\binom{2p}2
=\boxed{p^4+12p^3-3p+1.}
\tag{12}
$$

For every integer $p\ge8$,

$$
\binom{2p}{p-1}>p^4+12p^3-3p+1.
\tag{13}
$$

Indeed, at $p=8$ the two scalar quantities are $11440$ and $10217$. The binomial's successive ratio is greater than three, since

$$
\frac{\binom{2p+2}{p}}{\binom{2p}{p-1}}
=\frac{(2p+2)(2p+1)}{p(p+2)}>3.
$$

Writing $P(p)=p^4+12p^3-3p+1$, its successive ratio is less than two for $p\ge8$, because

$$
2P(p)-P(p+1)=p^4+8p^3-42p^2-43p-9>0.
$$

For the last inequality, $p^4-42p^2\ge22p^2$ and $8p^3-43p-9>0$ in this range. These are scalar inequalities for a general proof, not exterior-matrix instances.

**Corollary.** For every odd $q\ge7$, at $N=3q+3$ and $p=q+1$, a nonempty full coefficient open satisfies

$$
\boxed{\operatorname{Ann}(C)_p\cap\bigl((J_C)_p+X_2\bigr)=CV.}
\tag{14}
$$

The exceptional locus has codimension at least

$$
\binom{2p}{p-1}-p^4-12p^3+3p>0.
\tag{15}
$$

This controls forms beyond the [essential-support bound](exterior-geometry.md). To see it explicitly, take bases $u_1,\ldots,u_p$ of $U$ and $w_1,\ldots,w_{2p}$ of $W$, with the $u$ index read cyclically, and put

$$
\beta=\sum_{i=1}^p
\left(\prod_{j\notin\{i,i+1\}}u_j\right)w_{2i-1}w_{2i}.
\tag{16}
$$

Every summand lies in $\mathcal O_2(U)$. The form has full essential support $3p$: contraction in $W$ has a unique one-$W$ monomial for each coefficient, while contraction in $U$ vanishes only if the covector belongs simultaneously to the spans of the omitted adjacent pairs, whose intersection is zero. The two contractions have different $W$-degrees and cannot cancel.

It has no linear wedge annihilator either. A vector in $U$ would have to lie in every span of the retained $p-2$ vectors, whose intersection is zero. A vector in $W$ would have to lie in each of the mutually disjoint two-planes $\langle w_{2i-1},w_{2i}\rangle$, again forcing zero. Distinct $U$ supports separate these conditions.

Finally, every two summands of (16) share a $U$ factor when $p>4$, so $\beta^2=0$. In fact every form in $\mathcal O_2(U)$ is square-zero in that range, because $2(p-2)>p$. Thus (14) excludes an entire moving family containing factorless, full-support square-zero forms, even after an arbitrary actual Jacobian correction.

## Higher osculation and common factor

For arbitrary $k$, the exact sufficient condition is

$$
\boxed{r+2p^2+d_k\le R_p.}
\tag{17}
$$

This has a linear-in-$p$ asymptotic range. Let $H(t)=-t\log t-(1-t)\log(1-t)$, and let $\kappa_*$ be the unique root in $(0,2/3)$ of

$$
H(\kappa_*)+2H(\kappa_*/2)=2\log2.
\tag{18}
$$

The left side is strictly increasing up to $2/3$, and $\kappa_*\in(1/4,1/3)$. For each fixed $0<\kappa<\kappa_*$ and $k=\lfloor\kappa p\rfloor$, Stirling's formula and the monotonicity of the summands in (11) give

$$
\log d_k
=p\bigl(H(\kappa)+2H(\kappa/2)\bigr)+O(\log p),
\qquad \log R_p=2p\log2+O(\log p).
$$

Consequently (17) holds for all sufficiently large $p$. This is an asymptotic theorem in addition to the unconditional $k=2$ statement; no unspecified cutoff is substituted into (14).

A complementary full-support family consists of forms divisible by a decomposable $t$-vector. Let $Y_t$ be the cone of such forms. Its projective bundle over $\operatorname{Gr}(t,V)$ gives

$$
\dim Y_t\le t(3p-t)+\binom{3p-t}{p-t}.
\tag{19}
$$

Thus the exact condition

$$
r+t(3p-t)+\binom{3p-t}{p-t}\le R_p
\tag{20}
$$

excludes $Y_t$ modulo $J_C$ in the same sense as (14). For $t\sim\tau p$, the exponential term in (19) has rate

$$
f(\tau)=(3-\tau)H\!\left(\frac{1-\tau}{3-\tau}\right).
$$

This function is strictly decreasing for $0<\tau<1$. Let $\tau_*$ be its unique solution of $f(\tau_*)=2\log2$. Then for every fixed $\tau>\tau_*$, condition (20) holds for all sufficiently large $p$. This supplies a common-factor stratification distinct from essential support: a form with a common factor may still have full support.

## Remaining incidence

The conclusions retain $CV$ exactly and constrain the image of any hypothetical extra class in $E/J_C$. They do not put arbitrary cycle classes inside $J_C+X_2$, inside a higher osculating cone satisfying (17), or inside a common-factor cone satisfying (20).

The unresolved high-support incidence therefore consists of classes whose representatives remain geometrically complicated after every quadratic Jacobian correction. A proof that every additional generic class admits one of the excluded representatives would settle the corresponding first-wall branch, but no such reduction is established here. Nor do dimension bounds for the cones imply that an arbitrary small-dimensional cohomology subspace must meet them.

The affine perturbation argument applies to any other finite-dimensional operator family for which a uniform leading coefficient-fiber codimension is proved. Thus a stronger higher-differential rigidity theorem can be inserted into the same incidence mechanism with its own parameter dimension and fiber bound. This is a continuation option, not an assumed input.

The completed gains are the Jacobian-corrected cone theorem (6), the full-support second-osculating exclusion (14), and the exact higher-osculation and common-factor criteria (17), (20). No complete RC range or generic counterexample follows.
