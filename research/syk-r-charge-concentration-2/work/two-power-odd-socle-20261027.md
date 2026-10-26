# Forced odd socle for two symplectic powers

Date: 2026-10-27. Author: Lacia research team.

Status: an explicit nonzero subspace of the degree-$2q-5$ socle is proved for the diagonal two-power specialization, awaiting independent review. This specialization cannot witness vanishing of that socle. The statement does not assert an obstruction for a general coefficient, a kernel of the full fixed-column pencil, or a failure of RC.

The [unit entry](../ENTRY.md) was read in full and the Markdown style skill was applied. No finite exterior instance, enumeration, or numerical rank computation is used. The critical Hilbert function and the primitive kernel from the [two-power note](20261025-two-power-primitive-kernel.md) are not recalculated here; the new ingredient concerns the actual multiplication maps between singleton sectors.

## Statement

Let $s\ge1$, $q=2s+3$, and $n=3s+3$. Choose a decomposition

$$
W=\bigoplus_{i=1}^{n}W_i,\qquad
W_i=\langle e_i,f_i\rangle,\qquad z_i=e_i f_i,
$$

and put

$$
L=\sum_i z_i,\qquad A=\sum_i\lambda_i z_i,
\qquad
\mathsf Q=\Lambda W/(L^s,A^{s+1}),
\tag{1}
$$

where the $\lambda_i$ are pairwise distinct and nonzero. Then

$$
\boxed{
\dim\operatorname{Soc}(\mathsf Q)^{4s+1}
\ge 2^{2s-1}\binom{3s+3}{2s-1}.
}
\tag{2}
$$

More precisely, for $G=\prod_i\operatorname{SL}(W_i)$ there is an embedded submodule

$$
\boxed{
\bigoplus_{\substack{S\subset[n]\\|S|=2s-1}}
\bigotimes_{i\in S}W_i
\ \hookrightarrow\ \operatorname{Soc}(\mathsf Q)^{4s+1}.
}
\tag{3}
$$

There are explicit representatives. Set $\mu_i=\lambda_i^{-1}$ and choose a finite $t$ different from $0,\mu_1,\ldots,\mu_n$. Define

$$
B(t)=\sum_{i=1}^{n}\frac{z_i}{t-\mu_i}.
$$

For $|S|=2s-1$ and $\sigma_i\in\{e_i,f_i\}$, the classes

$$
\boxed{
\left[\left(\prod_{i\in S}\sigma_i\right)B(t)^{s+1}\right]
\in\mathsf Q^{4s+1}
}
\tag{4}
$$

are nonzero socle classes and are linearly independent as $S$ and the singleton choices vary. Ordering the exterior factors only changes their signs. Changing the admissible value of $t$ rescales the line belonging to each fixed singleton choice.

## Actual sector map

Fix $S$ with $|S|=2s-1$ and a singleton monomial $\sigma_S$. The remaining set $T=[n]\setminus S$ has

$$
m=s+4,\qquad d=s+1.
$$

Write

$$
T_T=\mathbb C[z_i:i\in T]/(z_i^2),\qquad
L_T=\sum_{i\in T}z_i,\qquad
A_T=\sum_{i\in T}\lambda_i z_i,
\qquad
Q_T=T_T/(L_T^s,A_T^{s+1}).
$$

The degree-$4s+1$ component with this singleton choice is $\sigma_S(Q_T)_d$. Multiplication by a vector in one pair acts as follows.

* For $i\in T$, multiplication by $e_i$ or $f_i$ creates that singleton and acts on the Boolean coefficient by the deletion map

    $$
    \delta_i:(Q_T)_d\longrightarrow(Q_{T\setminus\{i\}})_d,
    \qquad f\longmapsto f|_{z_i=0}.
    \tag{5}
    $$

* For $i\in S$, multiplication by the existing singleton is zero. Multiplication by its opposite creates the full pair and, up to an exterior sign, acts by the insertion map

    $$
    \iota_i:(Q_T)_d\longrightarrow(Q_{T\cup\{i\}})_{d+1},
    \qquad f\longmapsto z_i f.
    \tag{6}
    $$

The maps are well-defined for the same powers and the actual remaining weights. For insertion, $z_i(L_T+z_i)^s=z_iL_T^s$ and $z_i(A_T+\lambda_i z_i)^{s+1}=z_iA_T^{s+1}$. Thus a Boolean class gives a socle class precisely when every applicable map (5) and (6) kills it.

## Dual curve restriction

Use the standard differential pairing between Boolean monomials in $z_i$ and squarefree polynomials in variables $X_i$. The dual space

$$
V_T=(Q_T)_d^*
$$

is the space of degree-$d$ forms on $\mathbb P^{m-1}$ with multiplicities

$$
\bigl(s^m,2,1\bigr)
\tag{7}
$$

at the coordinate points $p_i$, the point $p_L=[1:\cdots:1]$, and $p_A=[\lambda_i]_{i\in T}$, respectively. This is the usual inverse-system description used in the existing two-power note. In this degree it also follows immediately: coordinate multiplicity $d-1=s$ means squarefreeness, while annihilation by $L_T^s$ and $A_T^{s+1}$ means multiplicity $2$ at $p_L$ and multiplicity $1$ at $p_A$.

These points lie on the rational normal curve

$$
C_T:\quad
t\longmapsto
\left[\prod_{r\in T\setminus\{i\}}(t-\mu_r)\right]_{i\in T}.
\tag{8}
$$

The coordinate points occur at $t=\mu_i$, $p_L$ at infinity, and $p_A$ at zero. Distinct nonzero weights give distinct marked points and a basis of degree-$(m-1)$ polynomials in (8).

Put $N=m-1=s+3$. Restriction to $C_T$ has degree $Nd$, and the prescribed zero orders in (7) sum to

$$
ms+2+1=(s+4)s+3=(s+3)(s+1)=Nd.
\tag{9}
$$

Consequently the image of

$$
\operatorname{res}_T:V_T\longrightarrow H^0(C_T,\mathcal O_{C_T}(d))
\tag{10}
$$

has dimension at most one.

It is exactly one. Partition the $m=s+4$ coordinate points into sets of sizes $s-1$, $2$, and $3$. Among the $m+2=N+3$ marked points, take the following $s+1=d$ omitted triples:

* $\{p_L,p_A,p_i\}$ for each coordinate point in the first set;
* $p_A$ together with the two coordinate points in the second set;
* the three coordinate points in the third set.

For each omitted triple, take the hyperplane through all the other $N$ marked points, and multiply the resulting $d$ linear equations. Any $N$ distinct points on a rational normal curve span a hyperplane, whose restriction has exactly those $N$ simple zeros. Each coordinate point is omitted once, $p_L$ is omitted $s-1$ times, and $p_A$ is omitted $s$ times. The product therefore has exactly the multiplicities (7), belongs to $V_T$, and is nonzero on $C_T$. This construction includes $s=1$, when the first set is empty. Thus

$$
\operatorname{rank}\operatorname{res}_T=1.
\tag{11}
$$

## Deletion image

The transpose of (5) includes a dual polynomial that is independent of $X_i$. Such a degree-$d$ polynomial has multiplicity at least $d=s+1$ at $p_i$, one greater than the requirement in (7). Its restriction to $C_T$ has zeros of total order at least $Nd+1$, and hence vanishes. Therefore

$$
\operatorname{im}\delta_i^*\subset\ker\operatorname{res}_T
\qquad(i\in T).
\tag{12}
$$

No claim about the rank of the individual deletion map is needed.

## Insertion image

Fix $i\in S$ and restore its Boolean variable, denoted $z_0$. A dual element for the target of (6) is a squarefree polynomial

$$
F(X,Y)=F_0(X)+YF_1(X),
\qquad \deg F=s+2=d+1.
$$

The transpose of insertion is $F\mapsto F_1$. The polynomial $F$ has multiplicities

$$
\bigl((s+1)^{s+5},3,2\bigr)
\tag{13}
$$

at $s+5$ coordinate points and the two power points on a rational normal curve $C_+\subset\mathbb P^{s+4}$. The coordinate point $p_0$ belongs to the restored variable $Y$. Projecting $C_+$ from $p_0$ gives exactly the curve $C_T$: its other coordinate polynomials have the common factor $t-\mu_i$, and cancelling that factor gives (8).

We use only the curve-multiplicity bound in [Laface–Postinghel–Santana Sánchez, Lemma 1.2](https://arxiv.org/html/2205.04184#S1.SS2), which recalls Castravet–Tevelev's bound. For $N'+3$ marked points on a rational normal curve in $\mathbb P^{N'}$, a degree-$D$ hypersurface with assigned multiplicities $a_j$ contains the curve with multiplicity at least $\max(\sum_j a_j-N'D,0)$. Here $N'=s+4$, $D=s+2$, and (13) gives

$$
(s+5)(s+1)+3+2-(s+4)(s+2)=2.
\tag{14}
$$

Thus every nonzero $F$ is double along $C_+$. It also has multiplicity at least $d$ at $p_0$. For any other point $p\in C_+$, restriction to the line $\overline{p_0p}$ has zeros of total order at least $d+2>D=d+1$. Therefore $F$ vanishes on that entire line, and hence on the cone joining $p_0$ to $C_+$.

For a point $X$ on the projected curve $C_T$, this cone contains the line on which $X$ is fixed and $Y$ varies. The identity $F_0(X)+YF_1(X)=0$ for all $Y$ forces $F_1(X)=0$. Therefore

$$
\operatorname{im}\iota_i^*\subset\ker\operatorname{res}_T
\qquad(i\in S).
\tag{15}
$$

This argument retains each restored weight. It uses no replacement of the insertion maps by unrelated maps and no maximal-rank assumption.

## Socle line and exterior reconstruction

Equations (12) and (15) show that the transpose of the nonzero rank-one restriction map (10) is contained in the common kernel of all actual multiplication maps (5) and (6). It therefore supplies a one-dimensional socle subspace for each fixed singleton choice.

For an admissible $t$, put

$$
b_T(t)=\sum_{i\in T}\frac{z_i}{t-\mu_i}.
$$

Evaluation at the point (8) is, up to a nonzero scalar and the factor $d!$, paired with $b_T(t)^d$. The product-of-hyperplanes construction shows that evaluation is nonzero away from the marked points. Since (10) has rank one, these powers give the same nonzero socle line as $t$ varies. Also

$$
\sigma_S b_T(t)^d=\sigma_S B(t)^d,
$$

because $\sigma_S z_i=0$ for every $i\in S$. This proves the representatives (4).

The singleton decomposition is a direct sum, so classes with different $S$ or different singleton choices are independent. The pairwise $\operatorname{SL}_2$ groups preserve $L$, $A$, and $B(t)$; for fixed $S$, the $2^{|S|}$ singleton choices form $\bigotimes_{i\in S}W_i$. Summing over $|S|=2s-1$ proves (2) and (3).

## Scope for the primitive symbol

The target degree is precisely $4s+1=2q-5$, the socle degree occurring in the [linear primitive-symbol note](20261025-fixed-column-linear-primitive-symbol.md). Hence replacing a general $\alpha$ there by the power $A^{s+1}$ cannot yield socle vanishing. This family already has the nonzero primitive kernel computed in the two-power note, so the injective-$C_\alpha$ exact sequence from the symbol note must not be applied to it without retaining that kernel and the resulting lifting ambiguity.

The explicit classes above are classes in the quotient by the two even powers. They have not been lifted through the remaining odd-coefficient equations of the full pencil. The result identifies a special-family obstruction to one proposed proof route and leaves the unrestricted coefficient problem open.
