# Gauge-uniform lower gap

Date: 2026-10-27. Author: Lacia.

Status: a uniform coefficient-incidence theorem, awaiting independent review. For every fixed pair of even coefficients and every odd $q\ge7$, a generic odd coefficient retains degree-$(q-3)$ injection throughout its entire natural affine gauge coset. In particular, the full union of canonical restricted-centroid subspaces is excluded at a generic actual coefficient. This does not exclude every solution of the mirror equation or prove the missing source-plane dimension estimate.

The [unit entry](../ENTRY.md) was reread in full. The Markdown style skill was applied. The proof uses the elementary exterior partition marginal behind the earlier [rank-stratum argument](exterior-tensor-stability-gap.md#rank-stratum-consequence); no finite exterior instance, enumeration, or numerical rank calculation is used.

## Coefficient theorem

Let $q\ge5$ be odd, let $\dim W=N=3q-3$, and put

$$
E=\Lambda W,\qquad X=E_{q-3},\qquad B=E_q,
\qquad d_X=\dim X,\quad d_B=\dim B.
$$

Define the closed bad coefficient locus

$$
\Sigma=\{\eta\in B:\eta:X\longrightarrow E_{2q-3}\text{ is not injective}\}.
$$

**Theorem.** One has

$$
\boxed{
\operatorname{codim}_B\Sigma\ge
3\binom{2q-2}{q-1}+1.
}
\tag{1}
$$

Consequently, for every fixed linear subspace $G\subseteq B$,

$$
\boxed{
\operatorname{codim}_B\overline{\Sigma+G}
\ge3\binom{2q-2}{q-1}+1-\dim G.
}
\tag{2}
$$

If the right side is positive, a nonempty Zariski open of coefficients $\beta$ has injective multiplication by every member of the full affine coset $\beta+G$ on $X$. The closure in (2) ensures that the stated good set is open; no properness of affine addition is assumed.

## Rank-stratum slope

For $a\in X$, let

$$
M_a:B\longrightarrow B^*,\qquad
M_a(u)(v)=\int_W auv.
$$

It is alternating because $q$ is odd. Let $Y\subset X\setminus\{0\}$ be an irreducible component of a constant-rank stratum, of rank $r$, and let $T=T_aY$ at a smooth point. Write $K=\ker M_a$, $t=\dim Y$. Differentiating kernel vectors along $Y$ gives

$$
\int_W c u v=0
\qquad(c\in T,\ u,v\in K).
\tag{3}
$$

Choose a Hermitian structure and form the normalized exterior partition tensor in $X\otimes B\otimes B$. Its one-slot densities are $I/d_X,I/d_B,I/d_B$, since each exterior power is irreducible under the unitary group. Equivalently, this follows by counting exterior basis partitions. Use dual restriction projections when treating the top product as a covector tensor.

Let $P_T,P_K$ be the corresponding orthogonal projections. Equation (3) kills the component with all three projection eigenvalues one. The operator

$$
H=P_T\otimes I\otimes I+I\otimes P_K\otimes I
+I\otimes I\otimes P_K-2I
$$

therefore has only nonpositive eigenvalues on the supported tensor components. Its expectation is

$$
\frac{t}{d_X}+2\frac{d_B-r}{d_B}-2\le0.
$$

Thus every such stratum satisfies the exact slope estimate

$$
\boxed{
\dim Y\le\frac{2d_X}{d_B}\,r
=\frac{q-2}{2(2q-1)}\,r.
}
\tag{4}
$$

No spectral stability refinement is needed: the slope is already strictly less than $1/4$.

For every $a\ne0$, exterior multiplication has rank at least

$$
\boxed{r\ge\binom{2q}{q}.}
\tag{5}
$$

To see this without assuming decomposability, choose a nonzero monomial coefficient $a_I$. A diagonal degeneration giving larger weight to the coordinates in $I$ has unique leading term $a_Ie_I$. Rank cannot increase in that limit. Multiplication by $e_I$ has the independent images indexed by all $q$-sets in the $2q$ complementary coordinates, giving (5).

## Bad coefficient incidence

Each rank stratum is conic. Its projectivization has dimension $\dim Y-1$, and over $[a]$ the coefficient fiber $\{\eta:a\eta=0\}$ has dimension $d_B-r$. By (4), its total incidence dimension is at most

$$
d_B-1-\left(1-\frac{q-2}{2(2q-1)}\right)r.
$$

Projecting the finite rank stratification gives

$$
\operatorname{codim}\Sigma
\ge1+\frac{3q}{2(2q-1)}\binom{2q}{q}
=1+3\binom{2q-2}{q-1}.
$$

The full incidence in $\mathbb P(X)\times B$ is closed, so its projection is exactly the closed noninjection locus $\Sigma$. This proves (1). Addition by $G$ increases dimension by at most $\dim G$, proving (2).

## Entire actual gauge coset

Fix arbitrary coefficients

$$
D\in E_{q-3},\qquad\alpha\in E_{q-1},\qquad
G_{D,\alpha}=D E_3+\alpha W\subseteq B.
$$

No central invertibility or genericity of $D,\alpha$ is needed for the following statement.

**Corollary.** For every odd $q\ge7$ and every fixed $(D,\alpha)$, one nonempty open in $B$ satisfies

$$
\boxed{
(\beta+D\theta+\alpha u):E_{q-3}\hookrightarrow E_{2q-3}
\quad\text{for every }\theta\in E_3,\ u\in W.
}
\tag{6}
$$

The closure of the exceptional coefficient set has codimension at least

$$
\boxed{
3\binom{2q-2}{q-1}-\binom{3q-3}{3}-(3q-3)+1>0.
}
\tag{7}
$$

Here is a uniform analytic verification of positivity. Binomial unimodality gives $\binom{2q-2}{q-1}\ge\binom{2q-2}{4}$. Put $t=q-7\ge0$. Direct polynomial expansion gives

$$
3\binom{2q-2}{4}-\binom{3q-3}{3}-(3q-3)
=\frac{q-1}{2}(4t^3+51t^2+200t+217)>0.
\tag{8}
$$

Since $\dim G_{D,\alpha}\le\binom{3q-3}{3}+N$, equations (2) and (8) prove the claim. The endpoint is included by the same symbolic inequality; no finite-instance certificate is used.

Allowing $(D,\alpha)$ to vary gives the same codimension bound relative to the full parameter space. Indeed the incidence with the added variables $\theta,u$ has fiber dimension bounded by (1) plus $\binom N3+N$, uniformly in $(D,\alpha)$. Its projected closure is proper by (7). Thus there is also one nonempty open of full triples with (6), which may be intersected with any established nonempty full-triple open.

## Canonical restricted centroid

Now assume $D:E_q\to E_{2q-3}$ is invertible, and write

$$
C_a=D^{-1}(a\wedge-),\qquad
K_a=\ker C_a,\qquad
L_a=K_a+D E_3\subseteq B.
$$

For every $a$, the space $L_a$ satisfies the restricted centroid identity

$$
uC_av=C_au\,v\qquad(u,v\in L_a).
\tag{9}
$$

For $u=k+D\theta$ and $v=l+D\eta$, one has $ak=al=0$, $C_au=a\theta$, and $C_av=a\eta$. Both sides of (9) are $Da\theta\eta$, with the same exterior order. These spaces supply the large nonscalar examples in the [decomposable-symbol note](20261027-decomposable-symbol-centroid-stratum.md).

However, (6) with $u=0$ proves simultaneously for **every nonzero** $a\in X$ that

$$
\boxed{\beta\notin L_a.}
\tag{10}
$$

Indeed $\beta=k+D\theta$ with $ak=0$ would give $a(\beta-D\theta)=0$, contradicting (6). This includes arbitrary symbols, without a decomposability or strength restriction. It charges the whole moving-symbol family using its actual exterior rank strata; a separate source-dimension cost is not added after (4).

The result excludes these canonical centroid fibers as possible locations of the generic actual coefficient. It does not prove that an arbitrary large centroid subspace equals $L_a$, or that the precise commutator kernel in the source-plane incidence lies in such a space. For a general $a$, the double-annihilator identity needed for that maximality can fail. Nor does (10) exclude every individual solution of $\beta C_a\beta=0$ outside $L_a$. Those distinctions retain the unresolved generic constant-kernel problem.
