# Small contraction space and the exterior clique

Date: 2026-10-25. Author: Lacia.

Status: a uniform classification in the first two possible dimensions of a contraction-dependent space, awaiting independent review. The second dimension uses a primary theorem on decompositions of rank-two exterior tensors. The unit [entry](../ENTRY.md) was reread in full. No finite exterior instance, enumeration, or numerical rank calculation is used.

## Statement

Let $H$ be a complex vector space of dimension $m$, let $\ell\ge5$ with $m\ge2\ell$, and let

$$
B\subset\Lambda^\ell H^*,\qquad t=\dim B.
$$

Suppose every vector has a nonzero contraction kernel in $B$:

$$
\ker\bigl[\iota_v:B\longrightarrow\Lambda^{\ell-1}H^*\bigr]\ne0
\qquad\text{for every }0\ne v\in H.
\tag{1}
$$

**Theorem.** Necessarily $t\ge\ell+1$. If $t\le\ell+2$, there is a unique $(\ell+1)$-dimensional subspace $F\subset H^*$ such that

$$
\boxed{\Lambda^\ell F\subseteq B.}
\tag{2}
$$

In particular, $t=\ell+1$ gives equality. Conversely, every $B$ containing a subspace of the form (2) satisfies (1). Thus the theorem classifies all spaces satisfying (1) in these two dimensions; no general-position assumption on $B$ is made.

The first-dimensional conclusion uses only elementary incidence and the classification of linear spaces of decomposable forms. The restriction $\ell\ge5$ in the next dimension is used to rule out a quadric divisor of decomposable forms.

## Contraction incidence

For $0\ne b\in\Lambda^\ell H^*$, let $s(b)$ be the dimension of its smallest support in $H^*$. Equivalently,

$$
s(b)=\operatorname{rank}\bigl[H\xrightarrow{\iota_{(-)}b}\Lambda^{\ell-1}H^*\bigr].
\tag{3}
$$

The equality follows by quotienting $H$ by the contraction kernel: the form descends to that quotient and has no further contraction kernel. In particular $s(b)\ge\ell$, with equality exactly for decomposable forms. The value $\ell+1$ is impossible, since every nonzero $\ell$-form on an $(\ell+1)$-dimensional space is decomposable.

Consider the closed projective incidence

$$
\mathcal I=
\{([v],[b])\in\mathbb P(H)\times\mathbb P(B):\iota_vb=0\}.
\tag{4}
$$

Over a locus $Y$ on which $s(b)=s$, the fibers of its second projection have dimension $m-s-1$, with the empty-fiber convention when $s=m$. Since (1) makes the first projection surjective, some rank stratum must satisfy

$$
\boxed{\dim Y\ge s.}
\tag{5}
$$

Using $s\ge\ell$ and $\dim\mathbb P(B)=t-1$ proves $t\ge\ell+1$.

When $t=\ell+1$, equality in (5) forces a dense open subset of $\mathbb P(B)$ to consist of decomposable forms. Decomposability is closed, so every form in $B$ is decomposable.

When $t=\ell+2$, forms of support at least $\ell+2$ contribute incidence dimension at most

$$
(\ell+1)+(m-\ell-3)=m-2.
$$

They cannot cover $\mathbb P(H)$. Since support $\ell+1$ does not occur, the covering must come from the decomposable locus

$$
Z=\mathbb P(B)\cap\operatorname{Gr}(\ell,H^*),
\tag{6}
$$

and some component of $Z$ of dimension at least $\ell$ must supply it.

## Linear space of decomposable forms

We use the following elementary description. A vector subspace of $\Lambda^\ell H^*$ consisting entirely of decomposable forms either has all supports containing one fixed $(\ell-1)$-plane, or has all supports contained in one fixed $(\ell+1)$-plane.

Here is a proof. Two distinct support planes in such a space intersect in dimension $\ell-1$: a sum of their volume forms is decomposable precisely in this case. Choose two of them, $U_1,U_2$, and put $R=U_1\cap U_2$, $F=U_1+U_2$. Any third $\ell$-plane adjacent to both either contains $R$ or lies in $F$. Indeed, if it does not contain $R$, its two $(\ell-1)$-dimensional intersections with $U_1,U_2$ span the whole third plane inside $F$. If a third plane lies in $F$ but does not contain $R$, then no plane containing $R$ and extending outside $F$ is adjacent to it: their intersection has dimension at most $\ell-2$. Thus all planes belong to one of the two stated families.

The first alternative cannot satisfy (1), even generically in $v$. Every form then has a fixed nonzero $(\ell-1)$-factor, so all its contraction kernels lie in the proper subspace $R^\perp\subset H$. In the second alternative, the full ambient space of such forms is $\Lambda^\ell F$, of dimension $\ell+1$.

This proves (2) when $t=\ell+1$. It also shows that $\mathbb P(B)$ cannot be contained in the Grassmannian when $t=\ell+2$: the second alternative has insufficient dimension, and the first cannot cover $\mathbb P(H)$.

## Quadric divisor bound

**Lemma.** Let $X=\operatorname{Gr}(\ell,H^*)$ in its Plücker embedding, and let $Q\subset X$ be an irreducible quadric hypersurface in a projective linear space $L$. If $L\not\subset X$, then

$$
\boxed{\dim Q\le4.}
\tag{7}
$$

Singular quadrics and quadric cones are included.

The primary input is [Galgano–Staffolani, *Identifiability and singular locus of secant varieties to Grassmannians*, Corollary 4.0.1 and Theorem 4.0.3](https://arxiv.org/pdf/2212.05811v3). They prove that an actual rank-two exterior tensor has a four-dimensional decomposition locus when its summands meet in codimension two, and has a unique decomposition when they meet in higher codimension. Thus every actual rank-two point outside $X$ has decomposition locus of dimension at most four.

To apply this, choose $z\in L\setminus X$; in particular $z\notin Q$. For a general $a\in Q$, the line $\langle z,a\rangle$ meets $Q$ in a second distinct point $b$. This holds for irreducible singular quadrics as well: projection from a point outside the quadric is generically a degree-two map, and the tangent directions form a proper closed locus. Both $a$ and $b$ lie in $X$, and $z\in\langle a,b\rangle$ is an actual rank-two tensor. The map $a\mapsto\{a,b\}$ has fibers of size two on this open subset. Hence its image in the decomposition locus of $z$ has dimension $\dim Q$. The cited bound proves (7), including any cone vertex.

## The second dimension

Return to $t=\ell+2$. Since $\mathbb P(B)\not\subset X$, its decomposable locus (6) is proper. The covering component furnished by (5) has dimension exactly $\ell$, hence is a hypersurface in $\mathbb P(B)\cong\mathbb P^{\ell+1}$.

The Grassmannian is defined by its Plücker quadrics. Therefore the irreducible equation of each such hypersurface component divides a nonzero restricted Plücker quadric and has degree one or two. A degree-two component would be an irreducible quadric of dimension $\ell\ge5$ spanning $\mathbb P(B)$, contrary to (7). Thus every covering component is a hyperplane $\mathbb P(B_0)$, with

$$
\dim B_0=\ell+1,
\qquad \mathbb P(B_0)\subset X.
$$

There are only finitely many components. At least one has contraction incidence dominating $\mathbb P(H)$: the other support strata have incidence dimension at most $m-2$, and a finite union of nondominant projective images cannot cover it. The linear-space description above excludes the common-$(\ell-1)$-factor alternative for this component. Consequently

$$
B_0=\Lambda^\ell F
$$

for an $(\ell+1)$-plane $F$, proving (2).

For uniqueness, if $F\ne F'$ are two such planes, their exterior spaces intersect in

$$
\Lambda^\ell F\cap\Lambda^\ell F'
=\Lambda^\ell(F\cap F'),
$$

which has dimension at most one. Their sum therefore has dimension at least $2\ell+1>\ell+2$, impossible inside $B$. Conversely, if (2) holds, then for every $v$ the kernel of evaluation $F\to\mathbb C$ has dimension at least $\ell$; its top exterior power supplies a nonzero element of $B$ killed by $\iota_v$. This completes the theorem.

## Seed meaning

In the seed graph construction, $\ell=q-2$, $\dim H=3q$, and $B=A_0^\perp$. Failure of every quotient projection

$$
A_0\longrightarrow\Lambda^{q-2}(H/\mathbb Cv)
$$

is exactly (1), by duality. For odd $q\ge7$, the theorem shows that every such obstruction with $\dim B\le q$ contains the unique exterior clique $\Lambda^{q-2}F$, with $\dim F=q-1$, and has at most one additional dimension beyond it. The contraction condition is automatic for such a clique, so it cannot alone eliminate the obstruction. The actual graph map and its small curvature must still be used to obtain a fixed vector factor.

This is a structural input for that division argument. It does not by itself prove a seed quotient witness, vanishing of the common radical, or RC.
