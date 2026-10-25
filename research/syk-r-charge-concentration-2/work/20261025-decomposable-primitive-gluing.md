# Gluing primitives on the decomposable multiplier section

Date: 2026-10-25. Author: Lacia research team. Status: new uniform structural theorem, awaiting independent review. The unit entry was read in full. No finite exterior instance, enumeration, or numerical rank calculation was used.

For a generic balanced coefficient, a low-rank class cannot have an irreducible, spanning decomposable multiplier section containing three mutually transverse support planes. On such a section the actual boundary primitives glue to multiplication by one vector, giving the full ambient binomial rank bound. This confines the remaining low-rank problem to exceptional Grassmannian sections. It does not prove that those exceptional sections are absent for the actual multiplier kernels.

## Statement

Let $q\ge5$ be odd, put $n=3q-2$ and $t=q-3$, and let $R$ have dimension $n$. For a balanced coefficient $\gamma\in\Lambda^qR$, write

$$
H=\operatorname{Ann}(\gamma)/(\gamma),\qquad B=H^{q+1}.
$$

For $0\ne b\in B$, choose a cycle representative $\widetilde b$ and set

$$
J_b=\ker\left[\Lambda^tR\xrightarrow{\ b\ }H^{2q-2}\right],
\qquad r=\rho(b)=\operatorname{codim}J_b.
\tag{1}
$$

The actual unique primitive map is

$$
F\widetilde b=\gamma P_b(F),
\qquad P_b:J_b\longrightarrow\Lambda^{t+1}R.
\tag{2}
$$

Let

$$
X_b=\operatorname{Gr}(t,R)\cap\mathbb P(J_b)
\tag{3}
$$

denote the reduced decomposable multiplier section in its Plücker embedding.

**Theorem.** There is a nonempty coefficient open, independent of $b$, such that the following holds for every balanced $\gamma$ in that open. Suppose $X_b$ is irreducible, its Plücker points span $\mathbb P(J_b)$, and it contains three support planes $L_1,L_2,L_3$ with

$$
L_1\oplus L_2\oplus L_3\subset R.
\tag{4}
$$

Then there is one vector $u\in R$ such that

$$
\boxed{\quad P_b(F)=Fu\qquad(F\in J_b).\quad}
\tag{5}
$$

Consequently,

$$
\boxed{\qquad
\rho(b)=\operatorname{rank}\left[
(\widetilde b-\gamma u):\Lambda^{q-3}R\longrightarrow\Lambda^{2q-2}R
\right]
\ge\binom{2q-3}{q-3}.
\qquad}
\tag{6}
$$

Thus every class with rank below the displayed binomial threshold has a decomposable multiplier section that fails at least one of the three stated conditions. No generic-position assumption is made about $J_b$ itself.

## Decomposable cycle exclusion

The required coefficient open has a simple uniform construction.

**Lemma.** For generic $\gamma\in\Lambda^qR$, no nonzero decomposable $\gamma$-cycle has degree $k\le2q-5$.

For a fixed $k$-plane $L$, with volume $v_L$, the equation $\gamma v_L=0$ is equivalent to the vanishing of the quotient coefficient $\gamma\bmod L$. It imposes exactly $\binom{n-k}{q}$ independent linear equations on $\gamma$. The incidence over $\operatorname{Gr}(k,R)$ therefore has coefficient-image codimension at least

$$
\binom{n-k}{q}-k(n-k).
\tag{7}
$$

Put $d=n-k\ge q+3$. The function $\binom dq/d=\binom{d-1}{q-1}/q$ increases with $d$, whereas $n-d$ decreases. It suffices to compare them at $d=q+3$. The difference in (7) there is

$$
\binom{q+3}{3}-(2q-5)(q+3)
=\frac{(q+3)(q^2-9q+32)}6>0,
\tag{8}
$$

because $q^2-9q+32=(q-4)(q-5)+12>0$ for $q\ge5$. Thus (7) is positive throughout the indicated degree range. The incidence projection is closed because its Grassmannian parameter is projective. Removing the finitely many proper image loci gives the claimed nonempty open, which can be intersected with the balanced open.

This excludes literal decomposable cycles, including any decomposable boundary. It is not an assertion that all cycles have few factors.

## Primitive division and pair compatibility

Let $F\in J_b$ be decomposable with support $L$. For each $x\in L$, equation (2) gives

$$
\gamma(xP_b(F))=0.
$$

The primitive $xP_b(F)$ has degree $q-1$, where balancedness gives injectivity. Hence $xP_b(F)=0$ for every $x\in L$. Joint annihilation by $L$ is divisibility by its volume. There is consequently a uniquely defined vector class

$$
u_F\in R/L,
\qquad P_b(F)=Fu_F.
\tag{9}
$$

This division uses only balancedness and is valid for every decomposable multiplier in $J_b$.

Now let $F,G\in J_b$ be decomposable with support planes $L,M$. Write $d=\dim(L+M)\le2t$, and choose a volume $v$ on $L+M$. There are forms $a_F,a_G$ of the same degree $d-t$ with

$$
a_FF=a_GG=v.
$$

Multiplying the two primitive equations by these forms and subtracting gives

$$
\gamma\bigl(a_FP_b(F)-a_GP_b(G)\bigr)=0.
$$

Using (9), this cycle is

$$
v(u_F-u_G).
\tag{10}
$$

If nonzero, it is decomposable of degree $d+1\le2t+1=2q-5$. The preceding lemma forces it to vanish. Thus the actual primitives obey

$$
\boxed{\qquad u_F-u_G\in L+M.\qquad}
\tag{11}
$$

This statement is independent of the lifts of $u_F,u_G$ and of the scaling of $F,G$. It says that the affine cosets $u_F+L$ and $u_G+M$ intersect.

## Common vector

Choose volumes $F_i$ on the three planes in (4). By (11), the affine cosets $u_{F_1}+L_1$ and $u_{F_2}+L_2$ intersect. Since $L_1\cap L_2=0$, their intersection contains a unique vector $u$.

Consider the relatively open subset

$$
X_b^\circ=
\{L\in X_b:L\cap(L_1+L_2)=0\}.
\tag{12}
$$

It is nonempty because it contains $L_3$. For $L\in X_b^\circ$, pair compatibility with $L_1$ and $L_2$ gives

$$
u_F-u\in(L+L_1)\cap(L+L_2)=L.
$$

Therefore $P_b(F)=Fu$ on all Plücker points of $X_b^\circ$. Irreducibility makes this open subset dense in $X_b$. The linear map $P_b-(-\wedge u)$ consequently vanishes on all of $X_b$. Its Plücker points span $\mathbb P(J_b)$, so the map vanishes on $J_b$, proving (5).

The proof also gives a variant without irreducibility: it suffices that two transverse planes $L_1,L_2\in X_b$ can be chosen so that the Plücker points in (12) span $\mathbb P(J_b)$. The stated theorem is an easily checked sufficient version of this condition.

## Actual rank and scope

Put $b_0=\widetilde b-\gamma u$. Equation (5) gives $Fb_0=0$ for every $F\in J_b$. Conversely, any literal degree-$t$ annihilator of $b_0$ annihilates its cohomology class and therefore belongs to $J_b$. Hence its literal degree-$t$ annihilator is exactly $J_b$, proving the rank equality in (6).

The form $b_0$ is nonzero because $b$ is a nonzero cohomology class. Choose a nonzero coordinate coefficient of $b_0$ on a $(q+1)$-subset $S$. Restrict multiplier columns to $(q-3)$-subsets $T\subset S^c$ and output rows to $S\cup T$. The resulting matrix is diagonal with nonzero diagonal coefficient, up to sign: another such column $T'$ contributes to that row only if $T'\subseteq T$, hence only if $T'=T$. Its size is $\binom{2q-3}{q-3}$, proving (6).

This theorem applies in particular to every fixed-column class $b\in K_D$ for an actual maximal-rank power $D=\Omega^{(q-3)/2}$, because $D\in J_b$. The argument does not require the [generic mixed-curvature vanishing](20261025-generic-fixed-column-mixed-curvature.md); it supplies an additional structural restriction on the classes that survive that vanishing theorem.

The remaining task is to understand the exceptional actual sections $X_b$: reducibility, failure to span $\mathbb P(J_b)$, or failure of the transverse-triple condition. The codimension $\rho(b)$ alone is not asserted to exclude any of these possibilities. In particular, one cannot replace the actual kernel $J_b$ by a general linear subspace when applying this result, and no ten-column separation theorem follows yet.
