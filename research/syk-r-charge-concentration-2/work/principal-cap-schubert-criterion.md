# Principal cap and a three-direction syzygy criterion

Date: 2026-10-23. Author: Lacia research team. Status: exact conditional reduction, awaiting review. The unit entry was read in full. No finite exterior instance or numerical multiplication-rank calculation was used.

The [principal conormal restriction cap](principal-conormal-quotient-cap.md) makes a substantially weaker fixed-generator condition sufficient for the remaining independent-pair incidence. The new condition permits half of one exterior coefficient space to remain in the common kernel of the three transverse maps. It replaces the previous requirement to bound the short polynomial relations of a single pencil by a quantity of order $D/q$.

The condition itself is not proved. In particular, this note establishes no new RC vanishing and does not remove the other branches of the full first-wall problem.

## Setting

Put

$$
n=3q+1,\qquad M=\binom nq,\qquad
e=\binom n{q-1},\qquad
K_q=\binom{3q-1}{q-1},\qquad
D=\binom{3q-1}{q-2},\qquad r=q-2.
$$

Let $q\ge51$ be odd. On a moving two-plane quotient $T$ of a full coefficient on dimension $3q+3$, let $\beta$ be the quotient coefficient and let

$$
W=\langle\beta,h,u\rangle\subset\operatorname{Ann}(\beta)^q,
\qquad \dim W=3,\qquad WW=0.
$$

Assume the strong quotient gap used in the [two-plane syzygy filtration](two-plane-syzygy-filtration.md): every further two-plane quotient of $\beta$ injects in degree $q-1$. Its currently available general source is the uniform four-plane FKN theorem, so its unspecified sufficiently-large-$q$ threshold is an additional hypothesis. The numerical threshold $q\ge51$ in this note does not replace that hypothesis.

For a coefficient quotient $Q$, write

$$
S_j(Q,W_Q)=\ker\left(W_Q\otimes\Lambda^jQ
\longrightarrow\Lambda^{q+j}Q\right),\qquad
s_j(Q,W_Q)=\dim S_j(Q,W_Q).
$$

The [principal cap](principal-conormal-quotient-cap.md) supplies one nonempty full coefficient open on which

$$
k:=\dim\operatorname{Ann}(\beta)^q<M/27
$$

for every moving two-plane quotient. Consequently, the [collective incidence](exceptional-quotient-collective-relation.md#moving-coefficient-consequence) and the two-plane filtration exclude the corresponding independent-pair obstruction if one further two-plane quotient $Q$ satisfies

$$
\lambda s_r(Q,W_Q)
<2e-2K_q-\frac{2M}{27}-5n+4,
\qquad \lambda=\frac{5q+2}{2q+2}.
\tag{1}
$$

Indeed, the necessary residual relation dimension is at least $2e-2k-5n+4$, while the filtration bounds the whole relation space by $2K_q+\lambda s_r(Q,W_Q)$. Using the whole relation space gives a sufficient condition regardless of the dimension of its contraction-generated subspace.

## Three transverse maps

Choose a general three-plane $A\subset T$ and put $R=T/A$. The image $W_R$ remains three-dimensional, and $\beta_R$ injects through degree $r$. Both facts are established in the [fixed-generator Schubert calculation](fixed-syzygy-schubert-line.md#schubert-line). Set

$$
Z_j=S_j(R,W_R),\qquad
C_j=\operatorname{coker}\left(W_R\otimes\Lambda^jR
\longrightarrow\Lambda^{q+j}R\right),\qquad
a=\dim Z_r,\quad b=\dim Z_{r-1}.
$$

After a splitting $T=A\oplus R$ and a basis $x_1,x_2,x_3$ of $A$, expand the same fixed generators as

$$
w_i=b_i+\sum_{j=1}^3x_jc_{ij}
+\text{terms of $A$-degree at least two}.
$$

Their exterior degrees are $\deg b_i=q$ and $\deg c_{ij}=q-1$. Define

$$
P_j:Z_r\longrightarrow C_{r-1},\qquad
P_j((v_i))=\left[\sum_i c_{ij}v_i\right],
$$

and the combined map

$$
\Phi_A:Z_r\longrightarrow A\otimes C_{r-1},\qquad
\Phi_A(v)=\sum_jx_j\otimes P_j(v),
\qquad g_A=\dim\ker\Phi_A.
\tag{2}
$$

The [surface calculation](fixed-syzygy-schubert-surface.md) identifies this combined map intrinsically. A splitting change alters the first transverse coefficients by contractions of $b_i$. Contracting $\sum_i b_iv_i=0$ shows that their summed change against $v$ lies in $\operatorname{im}M_{r-1}$, so the classes in (2) do not change. A basis change in $A$ changes the displayed coordinates of the same tensor map.

The maps for a Schubert line $A_1\subset L\subset A$, with $\dim A_1=1$ and $\dim L=2$, form the pencil obtained from a two-dimensional subspace of $A^*$. Varying $A_1$ gives every such subspace. Thus a general line supplies two general linear combinations of $P_1,P_2,P_3$.

Let $j_0$ be their common-kernel dimension. Then

$$
\boxed{\qquad j_0\le\frac{a+2g_A}{3}.\qquad}
\tag{3}
$$

Here is a direct dimension proof. Take a general basis of the three-dimensional direction space, so that the three pairwise common kernels all have dimension $j_0$. After quotienting their total common kernel, their pairwise-common-kernel subspaces have dimension $j_0-g_A$ and have a direct sum. If $v_{12}+v_{13}+v_{23}=0$, applying $P_1$ shows that $v_{23}$ is in the total common kernel; the other two follow in the same way. Therefore $3(j_0-g_A)\le a-g_A$, proving (3). The argument also covers a transverse map space of dimension less than three: choose the directions generally in $A^*$, with their actual linear dependences retained.

## Generic quotient bound

For this general line, let $\nu$ be the generic nullity of its pencil. The [Schubert identity](fixed-syzygy-schubert-line.md#schubert-line) gives the generic quotient relation dimension

$$
s_r(T/L,W_L)_{\mathrm{gen},\ell}=b+\nu.
\tag{4}
$$

Write its kernel bundle as $\bigoplus_i\mathcal O(-a_i)$, with $a_i\ge0$. Its image is a quotient of a trivial bundle and a subsheaf of a sum of $\mathcal O(1)$, so the degree argument already used in the [short-relation calculation](fixed-syzygy-schubert-line.md#short-polynomial-relation) gives $\sum_i(a_i+1)\le a$. There are exactly $j_0$ indices equal to zero. Charging two units for every other summand yields

$$
2\nu\le a+j_0.
$$

Together with (3) and (4), this proves

$$
\boxed{\qquad
s_r(T/L,W_L)_{\mathrm{gen},\ell}
\le b+\frac{2a+g_A}{3}.
\qquad}
\tag{5}
$$

Only the combined constant kernel of the three directions needs a new bound in (5). No lower bound on the nonconstant minimal polynomial degrees beyond positivity is used.

Since $\beta_R$ injects in degrees $r$ and $r-1$,

$$
a\le2\binom{3q-2}{q-2}
=\frac{2(2q+1)}{3q-1}D,
\qquad
b\le2\binom{3q-2}{q-3}
=\frac{2(q-2)}{3q-1}D.
\tag{6}
$$

Consequently, the single additional condition

$$
\boxed{\qquad g_A\le\frac D2\qquad}
\tag{7}
$$

at one admissible three-plane implies

$$
s_r(T/L,W_L)_{\mathrm{gen},\ell}
\le\frac{31q-17}{6(3q-1)}D.
\tag{8}
$$

It suffices to choose one point on this line where its generic kernel dimension is attained. The generic kernel over the whole two-plane Grassmannian is no larger. Neither this step nor (5) identifies the pullback of a kernel sheaf with the kernel of the restricted map at a rank-jump point.

## Exact margin

Condition (8) implies the sufficient inequality (1) for every odd $q\ge51$. In fact,

$$
\frac eM=\frac{q}{2q+2},\qquad
\frac{K_q}{M}=\frac{2q+1}{3(3q+1)},\qquad
\frac DM=\frac{q-1}{3(3q+1)}.
$$

Substitution and simplification give the exact positive margin

$$
\boxed{\quad
2e-2K_q-\frac{2M}{27}
-\lambda\frac{31q-17}{6(3q-1)}D
=\frac{3q^2-45q-22}{108(3q-1)(3q+1)}M.
\quad}
\tag{9}
$$

For $q\ge51$, the numerator exceeds $q^2$, while the denominator is smaller than $972q^2$. Also

$$
M\ge\binom{3q+1}{4}\ge\frac32q^4.
$$

The right side of (9) is therefore larger than $q^4/648>16q\ge15q+1=5n-4$. This retains the complete linear incidence cost and proves the strict inequality (1).

Asymptotically, the principal cap permits $s_r<(26/15+o(1))D$, while (7) gives $s_r\le(31/18+o(1))D$. Their small positive difference is enough because $D$ grows exponentially and the omitted geometric cost is linear; equation (9) supplies the uniform finite-parameter proof without relying on this asymptotic comparison.

## Remaining requirement

The theorem proved here is conditional: for every relevant fixed three-space $W$, finding one admissible $A$ with $g_A\le D/2$ excludes its independent-pair obstruction under the stated principal-cap and strong-gap hypotheses. A uniform proof of (7), or a suitable incidence estimate for its failure, is still missing.

The combined map (2) uses the same generators and their actual first transverse coefficients. Replacing those coefficients by independent matrices, or replacing its cokernel target by an unconstrained generic target, would change the problem. The higher transverse lifting obstruction recorded in the Schubert note also remains present. Thus the enlarged allowance in (7) is a concrete reduction of the remaining task, not a proof of its conclusion.
