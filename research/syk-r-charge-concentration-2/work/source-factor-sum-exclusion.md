# Source factor with bounded sum length

Date: 2026-10-25. Author: Lacia research team. Status: a coefficient-incidence consequence of the dual Gram rank theorem, awaiting independent review.

The unit [entry](../ENTRY.md) was reread in full and the Markdown style skill was applied. No finite exterior instance, enumeration, or numerical rank computation was used. This note combines the uniform [dual Gram rank](dual-gram-highest-weight-rank.md#statement) with the actual conormal in the [even-block barrier](source-factor-even-block-barrier.md#actual-conormal-target).

The result excludes diagonal conormal zeros whose source is a sum, or a limit of sums, of a controlled number of decomposable forms multiplied by powers of the symplectic form. The allowed number grows quadratically with the interaction degree. It does not bound the entire even-source Gram corank.

## Statement

Let $q=2p+5\ge11$ be odd, let $N=3q-3$, and fix a symplectic two-form $X$ on an $N$-dimensional space $W$. Put

$$
H=X^p,\qquad
D_q=\binom{q+5}{4},\qquad
d_q=2q(q-5)+1.
\tag{1}
$$

For a line $\ell=\mathbb Cx$, the quotient

$$
U_\ell=\ell^\perp/\ell
$$

is symplectic of dimension $M=3q-5$, with induced symplectic two-form $L$. Write

$$
\mathcal A_\ell=\Lambda^{q-5}U_\ell/\mathbb CL^p,
\qquad
\mathcal P_\ell=P_{U_\ell}^{q+1}.
\tag{2}
$$

For an integer $t\ge1$, let $\mathcal B_{t,\ell}\subseteq\mathbb P(\mathcal A_\ell)$ be the projective closure of sources represented by sums of at most $t$ terms

$$
a=\sum_{i=1}^t L^{p-j_i}u_i,
\qquad
1\le j_i\le p,
\qquad
u_i\in\Lambda^{2j_i}U_\ell\text{ decomposable}.
\tag{3}
$$

The scalar coefficient of each term is included in $u_i$. All terms and their sum are taken modulo $\mathbb CL^p$. The closure in this definition includes border decompositions; a literal expression (3) is not required.

In a local Darboux splitting $W=U_\ell\oplus\mathbb Cx\oplus\mathbb Cy$, write the actual coefficient as

$$
\eta=\beta+x\alpha+y\delta+xy\varepsilon.
\tag{4}
$$

Let $R_\delta:\mathcal A_\ell\to\mathcal P_\ell$ be the actual projected row, determined by

$$
L^{p-1}R_\delta(a)=\Pi(\delta a),
\tag{5}
$$

where $\Pi$ projects onto $L^{p-1}\mathcal P_\ell$. The product $aR_\delta(a)$ is well defined on the quotient (2), because $L^pR_\delta(a)=0$.

**Theorem.** The actual coefficient locus admitting a line $\ell$ and a source $[a]\in\mathcal B_{t,\ell}$ such that

$$
aR_\delta(a)=0
\tag{6}
$$

has codimension at least

$$
\boxed{D_q-t d_q-N+2.}
\tag{7}
$$

In particular, if

$$
\boxed{
1\le t\le
T_q:=\left\lfloor
\frac{\binom{q+5}{4}-3q+4}{2q(q-5)+1}
\right\rfloor,
}
\tag{8}
$$

one nonempty full coefficient open of $\eta\in\Lambda^qW$ excludes (6) simultaneously for every line and every source in (3), including their border limits. Taking $t=T_q$ gives one open for all the smaller allowed values of $t$, because these source families are nested. This statement does not require $a\in\ker G_\delta$ or assume injectivity of $R_\delta$.

The allowed threshold satisfies

$$
\boxed{T_q\ge\left\lfloor\frac{q^2}{48}\right\rfloor,}
\qquad
T_q=\frac{q^2}{48}+O(q).
\tag{9}
$$

## Diagonal coefficient rank

Fix a nonzero source $a\in\mathcal A_\ell$. Define the actual coefficient slice

$$
S_a:\Lambda^{q-1}U_\ell\longrightarrow\Lambda^{2q-4}U_\ell,
\qquad
S_a(\delta)=aR_\delta(a).
\tag{10}
$$

This is linear in $\delta$. For the primitive pairing

$$
Q(z,z')=\int_{U_\ell}L^{p-1}zz',
$$

one has

$$
\int_{U_\ell}\gamma\,S_a(\delta)
=Q(R_\gamma(a),R_\delta(a)).
\tag{11}
$$

Indeed, the complement to $L^{p-1}\mathcal P_\ell$ in the product $\gamma a$ lies in $L^p\Lambda^{q-1}U_\ell$ and pairs to zero with the primitive vector $R_\delta(a)$. Exterior duality identifies (10) with the dual Gram form $D_a$ of the cited theorem. Hence

$$
\boxed{\operatorname{rank}S_a\ge D_q\qquad(a\ne0).}
\tag{12}
$$

For each fixed line the restriction $\eta\mapsto\delta$ in (4) is surjective: every $\delta$ has the lift $y\delta$. Thus (6) imposes at least $D_q$ linear conditions on the full actual coefficient $\eta$ for each fixed nonzero source.

This rank argument uses the actual exterior tensor. The proof of (12), including its exact highest-weight calculation, is supplied by the separate dual Gram note and is not repeated here.

## Source parameter dimension

For a fixed $j$, the affine cone of decomposable $2j$-forms has dimension

$$
2j(M-2j)+1.
\tag{13}
$$

Multiplication by $L^{p-j}$ and passage to the quotient in (2) cannot increase this dimension. Since $2j\le2p=q-5<M/2$, the expression in (13) increases with $j$. Its maximum is

$$
(q-5)\bigl((3q-5)-(q-5)\bigr)+1
=2q(q-5)+1=d_q.
\tag{14}
$$

There is no base point on the projective decomposable locus when taking its image in $\mathbb P(\mathcal A_\ell)$. If $L^{p-j}u$ were a nonzero multiple of $L^p$, injectivity of $L^{p-j}$ in source degree $2j$ would give $u$ proportional to $L^j$. But $L^j$ has no nonzero linear annihilator in this range, whereas a nonzero decomposable $2j$-form does. The relevant injections are direct consequences of symplectic Lefschetz decomposition.

For every finite choice of indices $(j_1,\ldots,j_t)$, the cone of sums in (3) is an image of a product of $t$ cones, each of dimension at most $d_q$. Its closure therefore has affine dimension at most $td_q$. Taking the finite union over the indices and then projectivizing gives

$$
\boxed{\dim\mathcal B_{t,\ell}\le td_q-1.}
\tag{15}
$$

The same argument applies to the relative projective family over the line parameter space $\mathbb P(W)$. Consequently its dimension is at most

$$
(N-1)+(td_q-1).
\tag{16}
$$

The symplectic quotient $U_\ell$ is intrinsic. The source family in (3) and equation (6) consequently do not introduce parameters for a Darboux partner or complement. Concretely, up to the choice of generator of $\ell$, the coefficient $\delta$ is the image of $\iota_{\omega(x,-)}\eta$ in $\Lambda^{q-1}(\ell^\perp/\ell)$, where $\omega$ is the inverse symplectic form. This also explains the invariance of the zero equation under a change of local splitting.

## Coefficient incidence

Consider the incidence of actual coefficients, lines, and projective sources in the relative family (16), subject to (6). By (12), every coefficient fiber has dimension at most

$$
\dim\Lambda^qW-D_q.
$$

Together with (16), this bounds the total incidence dimension by

$$
\dim\Lambda^qW-D_q+td_q+N-2.
\tag{17}
$$

The source and line parameter family is projective, and (6) is a homogeneous closed equation. Its coefficient projection is therefore closed. Equation (17) proves the codimension bound (7). Positivity of that bound gives the nonempty open in (8).

For the explicit lower estimate in (9), the scalar identity

$$
48(D_q-N+1)-q^2d_q
=38q^3+141q^2+164q+432>0
\tag{18}
$$

shows that $\lfloor q^2/48\rfloor d_q\le D_q-N+1$. The asymptotic statement follows directly from the leading terms $D_q=q^4/24+O(q^3)$ and $d_q=2q^2+O(q)$.

## Conormal consequence

For $q\ge15$, intersect the coefficient open above with the established simultaneous shifted-row open. At any line, put

$$
K=\ker G_\delta,\qquad
j=\dim K,\qquad
z_a=R_\delta(a),
$$

and define the actual conormal product space

$$
\mathcal C_K
=\operatorname{span}\{a z_{a'}+a'z_a:a,a'\in K\},
\qquad c=\dim\mathcal C_K.
\tag{19}
$$

The homogeneous quadratic map

$$
F_K:K\to\mathcal C_K,\qquad a\mapsto a z_a
\tag{20}
$$

has the space in (19) as its polarization span. If $j>c$, its projective zero locus is nonempty and satisfies

$$
\boxed{
\dim\{[a]\in\mathbb P(K):a z_a=0\}\ge j-c-1.
}
\tag{21}
$$

Indeed, its coordinates are $c$ homogeneous quadrics in $j$ source variables; the projective dimension bound gives (21). The theorem proves that every point of this zero locus lies outside $\mathcal B_{t,\ell}$ for every $t$ allowed by (8).

There is also a direct linear-subspace consequence. If $V\subseteq K$ is a linear subspace with $\mathbb P(V)\subseteq\mathcal B_{t,\ell}$, then

$$
\boxed{\dim V\le c.}
\tag{22}
$$

Otherwise the same quadratic dimension argument on $V$ would produce a forbidden zero of (20). In particular, (22) applies when $V$ lies in the span of at most $t$ fixed forms of the type used in (3).

## Totally isotropic product subspace

The small conormal condition also supplies a large linear subspace on which every polarized product vanishes. Retain the notation in (19), and write

$$
\mu(a,b)=a z_b+b z_a\in\mathcal C_K.
$$

There exists a subspace $\mathcal L\subseteq K$ such that

$$
\boxed{
\dim\mathcal L\ge\left\lfloor\frac{j}{c+1}\right\rfloor,
\qquad
\mu(\mathcal L,\mathcal L)=0.
}
\tag{23}
$$

Here total isotropy concerns all $c$ scalar symmetric forms obtained from $\mu$, not only one chosen linear combination.

To prove (23), suppose an isotropic subspace $\mathcal L_r$ of dimension $r$ has been constructed. Its simultaneous orthogonal space

$$
V_r=\{v\in K:\mu(v,\mathcal L_r)=0\}
$$

has codimension at most $cr$ in $K$ and contains $\mathcal L_r$. The symmetric forms descend to $V_r/\mathcal L_r$, whose dimension is at least $j-(c+1)r$. Whenever this dimension exceeds $c$, their $c$ diagonal homogeneous quadrics have a common nonzero zero over $\mathbb C$. A representative of that zero extends $\mathcal L_r$ by one isotropic dimension. This applies at every step $r<\lfloor j/(c+1)\rfloor$ and proves (23), including $c=0$.

The even source degree now gives a literal exterior-product identity. For $a,b,d\in\mathcal L$, the three relations

$$
b z_d+d z_b=0,\qquad
a z_b+b z_a=0,\qquad
a z_d+d z_a=0
$$

imply

$$
ab z_d=-ad z_b=bd z_a=-ab z_d.
$$

All source and output degrees are even, so these rearrangements introduce no exterior signs. Characteristic zero therefore yields

$$
\boxed{
\mathcal L^2R_\delta(\mathcal L)=0
\quad\text{in }\Lambda^{3q-9}U_\ell
=\Lambda^{M-4}U_\ell.
}
\tag{24}
$$

The primitive relation and the Gram radical condition are retained:

$$
\boxed{
R_\delta(\mathcal L)\subseteq P_{U_\ell}^{q+1},
\qquad
\delta R_\delta(\mathcal L)=0,
\qquad
\dim R_\delta(\mathcal L)=\dim\mathcal L.
}
\tag{25}
$$

The last equality uses the simultaneous shifted-row open. For the middle identity, $a\in K$ says $R_\delta^*Qz_a=0$; the exact adjoint product formula identifies this with $\delta z_a=0$.

In particular, a remaining conormal stratum with $c\le N-1$ supplies

$$
\boxed{\dim\mathcal L\ge\left\lfloor\frac jN\right\rfloor.}
\tag{26}
$$

Every nonzero $a\in\mathcal L$ satisfies $a z_a=0$, since $\mu(a,a)=2a z_a$. On the coefficient open from (8), no such $a$ belongs to $\mathcal B_{T_q,\ell}$. Thus (23)--(26) produce two equally large actual source and primitive-output spaces, with the stated near-top triple product zero, while every nonzero source requires more than $T_q$ summands even in the border sense. This is a reduction of the remaining product-space problem, not a contradiction.

## Remaining scope

For $q\ge31$, this result can be imposed on the same coefficient open as the even-block barrier. If a remaining large radical has conormal product dimension at most the moving-line cost $N-1$, then (21) produces a large family of diagonal zeros, all of which require more than $T_q$ summands even after taking border limits. This removes a substantially larger source family than the individual highest-weight or decomposable locus.

An unrestricted large radical may avoid every such family of bounded sum length. The subspace in (23)--(26) retains additional actual exterior constraints on that remaining possibility, but no lower bound forcing $\dim\mathcal C_K>N-1$ follows here. No uniform bound on the even-source corank, complete source-factor exclusion, or R-charge concentration theorem is claimed.
