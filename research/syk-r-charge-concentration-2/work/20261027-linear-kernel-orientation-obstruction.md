# Linear-kernel obstruction to the orientation witness

Date: 2026-10-27. Author: Lacia research team.

Status: an exact obstruction to extending the explicit constant-kernel witness to a linear-kernel witness. For every odd $q\ge11$, that coefficient has a large space of actual reduced linear kernels, independently of the even coefficient. The obstruction persists under the removed odd coefficient directions. No generic linear-kernel conclusion is claimed.

The [unit entry](../ENTRY.md) was read in full. No finite exterior instance, enumeration, or numerical rank computation is used. The Markdown style skill was applied.

## Retained linear equation

Use

$$
q=2s+3\ge5,\qquad n=3s+3,\qquad
W=E\oplus F,
\qquad E=\langle e_1,\ldots,e_n\rangle,
\quad F=\langle f_1,\ldots,f_n\rangle,
$$

and put $L=\sum_i e_if_i$, $D=L^s$, and

$$
M=(D:\Lambda^{2s+3}W\longrightarrow\Lambda^{4s+3}W)^{-1},
\qquad B=\Lambda^{2s}W/\mathbb CD.
$$

For actual coefficients $\alpha\in\Lambda^{2s+2}W$ and $\beta\in\Lambda^{2s+3}W$, write

$$
\begin{aligned}
A_\beta&=\beta M\beta,\\
B_{\beta,v}&=\beta M(v\alpha)+(v\alpha)M\beta,\\
C_{\alpha,v}&=(v\alpha)M(v\alpha),\\
T_{\tau,v}&=\tau^2A_\beta-\tau B_{\beta,v}+C_{\alpha,v}.
\end{aligned}
\tag{1}
$$

A homogeneous degree-one unknown has the form

$$
u(\tau,v)=\tau u_0+u_1(v),
\qquad u_0\in B,\quad u_1\in W^*\otimes B.
$$

The full equation is exactly

$$
\boxed{
\begin{aligned}
C_{\alpha,v}u_1(v)&=0,\\
C_{\alpha,v}u_0-B_{\beta,v}u_1(v)&=0,\\
A_\beta u_1(v)-B_{\beta,v}u_0&=0,\\
A_\beta u_0&=0.
\end{aligned}
}
\tag{2}
$$

All four equations use the same $\beta$ and the same coefficient tensor $u_1$. In particular, $C_{\alpha,v}u_1(v)=0$ does not say that every coefficient of $u_1$ lies in the constant infinity radical. The constant paired-sector reduction cannot be applied coefficientwise without an additional argument.

## Ordinary annihilator branch

For every $\alpha$ and $\beta$, there is a canonical injection

$$
\boxed{
\operatorname{Ann}(\beta)^{2s-1}
\hookrightarrow
\{u\in(\mathbb C\tau\oplus W^*)\otimes B:T_{\tau,v}u=0\},
\qquad \xi\longmapsto[v\xi].
}
\tag{3}
$$

Indeed, if $\beta\xi=0$, then

$$
(\tau\beta-v\alpha)(v\xi)
=-\tau v\beta\xi=0.
\tag{4}
$$

Thus the inner multiplication in the actual pencil already vanishes; every equation in (2) follows, with $u_0=0$.

To check injectivity after the scalar quotient, suppose $v\xi=c(v)D$ for every $v$. Multiplying by $v$ gives $c(v)vD=0$. Lefschetz injection of $D:\Lambda^1W\to\Lambda^{2s+1}W$ implies $vD\ne0$ for every nonzero $v$, so $c(v)=0$. An exterior form of degree below $\dim W$ annihilated by every vector is zero. Hence $\xi=0$.

Consequently, injection of multiplication by $\beta$ in degree $q-4$ is a necessary condition for reduced linear-kernel vanishing. It is not asserted to be sufficient.

## Bidegree obstruction

The explicit coefficient $\beta_0$ from the [mixed constant-kernel theorem](20261027-diagonal-mixed-constant-kernel.md#one-actual-coefficient) has bidegree

$$
\beta_0\in\Lambda^{2s+1}E\otimes\Lambda^2F.
\tag{5}
$$

The following conclusion holds for every coefficient of this bidegree, not only for that particular formula.

Decompose a degree-$(2s-1)$ source by its $F$-degree:

$$
\Lambda^{2s-1}W
=\bigoplus_{b=0}^{2s-1}
\Lambda^{2s-1-b}E\otimes\Lambda^bF.
$$

Multiplication by (5) sends its $b$th summand into

$$
\Lambda^{4s-b}E\otimes\Lambda^{b+2}F.
\tag{6}
$$

If $0\le b\le s-4$, its $E$-degree exceeds $n=3s+3$, so this product is zero. Therefore, for every $s\ge4$,

$$
\boxed{
\bigoplus_{b=0}^{s-4}
\Lambda^{2s-1-b}E\otimes\Lambda^bF
\subseteq\operatorname{Ann}(\beta_0)^{2s-1}.
}
\tag{7}
$$

Combining (3) and (7) gives the exact lower bound

$$
\boxed{
\dim\ker T\big|_{\text{coefficient degree }1}
\quad\ge\quad
\sum_{b=0}^{s-4}
\binom{3s+3}{2s-1-b}\binom{3s+3}{b}
\ \ge\ \binom{3s+3}{2s-1},
\qquad s\ge4.
}
\tag{8}
$$

These are reduced polynomial kernels. They exist for every $\alpha$, including every diagonal coefficient used to eliminate the reduced constant kernel.

There is also a uniform dimension bound before the whole-source vanishing range. Restricting multiplication to $\Lambda^{2s-1}E$ gives

$$
\dim\bigl(\operatorname{Ann}(\beta_0)^{2s-1}
\cap\Lambda^{2s-1}E\bigr)
\ge
\max\left\{0,
\binom{3s+3}{2s-1}
-\binom{3s+3}{4s}\binom{3s+3}{2}\right\},
\tag{9}
$$

with a binomial coefficient interpreted as zero above its range. No rank assertion for a finite exterior instance is needed for (7)–(9).

## Coefficient quotient

The obstruction cannot be removed by adding the coefficient directions already quotiented out in the constant analysis.

For $\eta\in\Lambda^3W$, one has the exact operator identity

$$
\boxed{
T^{\alpha,\beta+D\eta}_{\tau,v}
=T^{\alpha,\beta}_{\tau,v}.
}
\tag{10}
$$

To verify it, put $\delta=\tau\beta-v\alpha$. The cross terms are

$$
\tau\delta M(D\eta u)+\tau D\eta M(\delta u)
=\tau\delta\eta u+\tau\eta\delta u=0,
$$

because $\delta$ and $\eta$ both have odd degree. The remaining added term is $\tau^2D\eta^2u=0$.

For $x\in W$, the other removed direction is an invertible change of parameter:

$$
\boxed{
T^{\alpha,\beta+\alpha x}_{\tau,v}
=T^{\alpha,\beta}_{\tau,v-\tau x}.
}
\tag{11}
$$

Thus the existence and dimension of homogeneous polynomial kernels are invariant under the actual coefficient equivalence generated by $D\Lambda^3W+\alpha W$. In particular, for

$$
\beta=\beta_0+D\eta+\alpha x,
\qquad \beta_0\xi=0,
$$

the same actual pencil has the reduced linear kernel

$$
\boxed{u(\tau,v)=(v-\tau x)\xi.}
\tag{12}
$$

The parameter change now supplies the required $\tau$ coefficient as well. The obstruction therefore concerns the entire coefficient class of the orientation witness, rather than a poor choice of representative.

## Lost block separation

The constant proof writes, for paired $u$, each high-singleton coefficient block as

$$
\operatorname{id}_{V_S}\otimes\mathsf M_U^\alpha(u),
\qquad |S|=2s+1,\quad U=S^c.
$$

The vector slot and output monomial identify the block $S$ in that calculation. For a linear unknown, the equation $B_{\beta,v}u_1(v)$ symmetrizes two vector slots. Even if one restricts temporarily to paired coefficient vectors of $u_1$, the constant disjointness argument no longer applies directly.

More explicitly, an exterior output with singleton set $T$ of size $2s$ can arise from the mixed vector at pair $i$ and coefficient block $S=T\cup\{i\}$. A term of $u_1$ indexed by a vector at pair $j$ then contributes to the same quadratic parameter monomial as the reversed assignment: mixed vector at $j$, coefficient of $u_1$ at $i$, and coefficient block $S'=T\cup\{j\}$. When the inherited singleton orientations match on $T$, these contributions occupy the same output coordinate. Their separation would require a new condition, such as a suitable orientation assignment or additional equations; full flattening of each individual constant block does not establish it.

For general $u_1$, its coefficients need not be paired at all. The exact kernels in (7) provide a concrete manifestation of this larger issue. The constant paired reduction and full orientation flattening are both valid, but their use in the constant theorem does not extend to arbitrary linear coefficient tensors.

## Scope

The explicit constant-kernel witness is therefore not a linear-kernel witness for any odd $q\ge11$, and its removed coefficient directions cannot repair this failure. The ordinary annihilator branch (3) is one definite condition that a new coefficient family must eliminate. The coupled system (2), including possible nonordinary secondary kernels after that branch is removed, remains the actual problem.
