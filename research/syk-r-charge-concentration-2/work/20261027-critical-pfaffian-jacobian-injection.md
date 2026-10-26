# Injection of the actual maximal-Pfaffian Jacobian

Date: 2026-10-27. Author: Lacia research team.

Status: a uniform actual parameter-open result, awaiting independent review. For every odd $q\ge5$, the maximal-Pfaffian map on matrices of body two-forms has injective differential on a nonempty open. This removes the Jacobian-kernel term from the [high odd block identity](20261027-critical-wick-high-odd-jacobian.md). The radical of the pairing restricted to the Jacobian image remains uncontrolled.

The [unit entry](../ENTRY.md) was reread in full. No finite exterior instance, enumeration, numerical rank certificate, or additional review of a completed result is used.

## Statement and actual point

Let $q=2m+1\ge5$, let $\dim A=q$ and $\dim B=2q$, and put

$$
\mathcal D=\Lambda^2A^*\otimes\Lambda^2B.
$$

An element $\beta\in\mathcal D$ is a skew $q$-by-$q$ matrix of actual body two-forms. Let

$$
P_i(\beta)=(-1)^{i-1}\operatorname{Pf}(\beta_{\widehat i,\widehat i}),
\qquad
J_\beta=dP_\beta:
\mathcal D\longrightarrow A\otimes\Lambda^{q-1}B,
\tag{1}
$$

where an oriented volume of $A$ identifies the otherwise common determinant twist.

**Theorem.** There is a nonempty open in $\mathcal D$ on which

$$
\boxed{\qquad \ker J_\beta=0.\qquad}
\tag{2}
$$

An explicit point witnessing (2) is obtained by writing $B=X\oplus Y$, with bases $x_1,\ldots,x_q$ and $y_1,\ldots,y_q$, and setting

$$
\boxed{\qquad
\beta^0_{ij}=x_i y_j-x_j y_i.
\qquad}
\tag{3}
$$

The entries in (3) couple individual body vectors. They are not assigned independent values during the proof. The derivative is taken in the entire parameter space $\mathcal D$, rather than only within the family (3).

## Pfaffian coefficient

For an ordered even set $T\subset[q]$ of size $2r$, the Pfaffian of the restriction of (3) is

$$
\operatorname{Pf}(\beta^0_{T,T})
=r!\sum_{\substack{S\subset T\\|S|=r}}
\prod_{i\in T}^{\text{in increasing order}}
\begin{cases}
x_i,&i\in S,\\
y_i,&i\notin S.
\end{cases}
\tag{4}
$$

In particular, every displayed coefficient is nonzero. To prove (4), fix one balanced choice of $x$ and $y$ labels. Only matchings joining an $x$ label to a $y$ label contribute. There are $r!$ of them. The Pfaffian matching sign and the exterior reordering sign cancel, so all contributions have the displayed positive sign in the index-ordered body monomial. This proves (4) for the whole parameter range.

Thus $P_a(\beta^0)$ is $(-1)^{a-1}m!$ times the balanced sum in (4) on $T=[q]\setminus\{a\}$. It is nonzero. The derivative in a single entry $\delta_{ij}$ uses the analogous balanced Pfaffian on $[q]\setminus\{a,i,j\}$, of size $2m-2$.

## Symmetry and complete source decomposition

Identify $X$ and $Y$ with two copies of $A$. The diagonal action of $\operatorname{GL}(A)$ on the carrier and the two body copies fixes the tensor (3). The body transformations

$$
x_i\longmapsto t x_i,\qquad
y_i\longmapsto t^{-1}y_i,
\qquad t\in\mathbb C^*,
\tag{5}
$$

and the reflection $x_i\leftrightarrow y_i$ also fix it. Consequently $J_{\beta^0}$ is equivariant for these symmetries, after retaining the same determinant twist on its target.

Split the source according to the weights $2,0,-2$ of (5). The weight-two and weight-minus-two spaces are each

$$
\Lambda^2A^*\otimes\Lambda^2A
=\mathbb C\oplus\mathfrak{sl}(A)\oplus W_e,
\tag{6}
$$

where $W_e$ has highest weight $(1,1,0^{q-4},-1,-1)$. The weight-zero space splits under reflection into

$$
\begin{aligned}
\mathcal D_0^+
&=\Lambda^2A^*\otimes\Lambda^2A
=\mathbb C\oplus\mathfrak{sl}(A)\oplus W_e,\\
\mathcal D_0^-
&=\Lambda^2A^*\otimes\operatorname{Sym}^2A
=\mathfrak{sl}(A)\oplus W_s,
\end{aligned}
\tag{7}
$$

where $W_s$ has highest weight $(2,0^{q-3},-1,-1)$.

For clarity, these are complete decompositions, not selected submodules. They follow by writing $\Lambda^2A^*=\Lambda^{q-2}A\otimes(\det A)^{-1}$ and applying the exterior or symmetric two-box Pieri rule. In the exterior case the three partitions are $(1^q)$, $(2,1^{q-2})$, and $(2,2,1^{q-4})$. In the symmetric case they are $(2,1^{q-2})$ and $(3,1^{q-3})$. Removing the determinant twist gives (6)–(7).

Every constituent in each displayed symmetry sector has multiplicity one. Distinct weights in (5) cannot cancel under $J_{\beta^0}$. The two weight-zero adjoint constituents in (7) have opposite reflection eigenvalues, so their images cannot cancel either. It therefore suffices to show that the derivative is nonzero on each listed constituent.

## Weight-two constituent

The scalar constituent is the variation

$$
\delta_{ij}=x_i x_j.
$$

The body shear $y_i\mapsto y_i+t x_i$ changes $\beta^0$ by $2t\delta$. Its derivative on (4) is nonzero: a target monomial with $m+1$ $x$ labels and $m-1$ $y$ labels has $m+1$ contributing preimages, all with the same sign. Thus $J_{\beta^0}$ is nonzero on the scalar constituent.

For the adjoint constituent, take $d_1=1$, $d_2=-1$, and $d_i=0$ otherwise, and put

$$
\delta_{ij}=(d_i+d_j)x_i x_j.
\tag{8}
$$

This is the image of a traceless diagonal endomorphism under its action on $\Lambda^2A$. It is induced by $y_i\mapsto y_i+t d_i x_i$. On $P_2$, the only active index is $1$, so the derivative is $x_1\iota_{y_1^*}P_2$, which is nonzero by (4).

For $W_e$, take the variation with its only independent nonzero entry

$$
\delta_{12}=x_3x_4.
\tag{9}
$$

Its weight $e_3+e_4-e_1-e_2$ occurs only in $W_e$ among (6). In the third component of its derivative, the remaining Pfaffian uses the indices $4,5,\ldots,q$. Choose a balanced monomial there containing $y_4$. Such a monomial exists because $m\ge2$. Its product with $x_3x_4$ is nonzero, so $J_{\beta^0}(\delta)\ne0$.

This proves injectivity on the entire weight-two space. Reflection gives the weight-minus-two assertion.

## Weight-zero constituent

In the reflection-positive space, the scalar variation is $\delta=\beta^0$. Euler's identity gives

$$
J_{\beta^0}(\beta^0)=mP(\beta^0)\ne0.
\tag{10}
$$

Its adjoint variation is

$$
\delta_{ij}=(d_i+d_j)(x_i y_j-x_j y_i),
\tag{11}
$$

with the same traceless diagonal $d$. Scale both $x_i$ and $y_i$ by $1+t d_i$. Every monomial in $P_a$ uses each index other than $a$ once, so its derivative is

$$
\left(\sum_{i\ne a}d_i\right)P_a=-d_aP_a.
$$

This is nonzero for $a=2$.

For the reflection-positive $W_e$, use the sole independent entry

$$
\delta_{12}=x_3y_4-x_4y_3.
\tag{12}
$$

Again its physical/carrier weight is $e_3+e_4-e_1-e_2$. In derivative component $3$, choose a balanced remaining monomial containing $x_4$. The first term of (12) produces a nonzero monomial containing $x_3x_4y_4$. The second term contains $y_3$ instead of $x_3$, so it cannot cancel that coefficient. Thus this constituent is active.

In the reflection-negative space, the adjoint variation is

$$
\delta_{ij}=(d_i-d_j)(x_i y_j+x_j y_i).
\tag{13}
$$

It is induced by $x_i\mapsto(1+t d_i)x_i$ and $y_i\mapsto(1-t d_i)y_i$. On $P_2$, only index $1$ is active. Each balanced monomial containing $x_1$ has derivative coefficient $+1$, and each containing $y_1$ has coefficient $-1$. These are different body monomials, so the derivative is nonzero.

Finally, a vector belonging only to $W_s$ is given by

$$
\delta_{12}=x_3y_3.
\tag{14}
$$

Its weight is $2e_3-e_1-e_2$, which is absent from the adjoint. In component $3$, the remaining Pfaffian uses only indices $4,\ldots,q$. It is nonzero by (4), and multiplication by $x_3y_3$ is injective on that coordinate exterior algebra. Hence the derivative in (14) is nonzero.

Every constituent of (6)–(7) is therefore active. Equivariance and irreducibility make the restriction to each one injective; the weight and reflection distinctions separate the repeated isomorphism types. This proves injectivity at (3). Nonvanishing of a full source-rank minor is an open condition in the actual two-form parameters, proving (2).

## Consequence for the high odd block

Let $L_\beta=\operatorname{im}J_\beta$. Intersect the injection open with the notation and identity of the [Jacobian pullback theorem](20261027-critical-wick-high-odd-jacobian.md). On this nonempty open, that theorem becomes

$$
\boxed{\qquad
\operatorname{rad}M_{q-2}(\beta)
\cong L_\beta\cap L_\beta^{\perp_{M_1}},
\qquad
\operatorname{corank}M_{q-2}(\beta)
=\dim(L_\beta\cap L_\beta^{\perp_{M_1}}).
\qquad}
\tag{15}
$$

The canonical line $\mathbb C\beta$ maps isomorphically to $\mathbb CP$, up to the nonzero scalar $m$. In particular $P\ne0$ on the injection open.

The injection open also meets the established [nonsingular highest-even-block open](20261027-critical-wick-top-even-block.md), since both are nonempty opens in the same irreducible space $\mathcal D$. Thus one actual common coefficient can have both properties, even though the two proofs use different specializations.

This closes the Jacobian-kernel part of that reduction for the unrestricted actual coefficient family. It does not show that the restricted radical in (15) is the ambient radical of $M_1$, and it does not bound the former by its parity minimum. The point (3) is used to establish differential injection only; no small-corank assertion is made for its Wick blocks or its completed critical coefficient. The three-form Tor problem and the non-paired second-block construction remain separate requirements.
