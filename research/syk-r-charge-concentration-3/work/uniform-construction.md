# Universal quadratic relation action

Date: 2026-10-28. Status: complete general derivation, awaiting independent review. The exact all-$q$, all-$N$ RC proposition remains unresolved. No finite parameter enumeration or numerical rank certificate is used.

The [entry](../ENTRY.md) and [specified proposition](../input/39-syk-r-charge-concentration.md) were read in full. The inherited [universal cycle identity](../../syk-r-charge-concentration-2/work/generic-cycle-rigidity.md) already proves annihilation of universal cohomology by every exterior form of degree at least $q$. The inherited [derivative gap](../../syk-r-charge-concentration-2/work/generic-defect-divisibility.md#higher-derivative-gap) correctly prevents ordinary coefficient differentiation from descending to cohomology. The construction below passes instead to quadratic wedge relations. Their differential operators do descend, and their induced actions are linear over the coefficient ring.

## Setup

Let $q\ge3$ be odd, $V=\mathbb C^N$, $A=\Lambda^qV$, and $S=\operatorname{Sym}(A^*)$. Fix a basis $a_1,\ldots,a_M$ of $A$, with dual coordinate functions $c_1,\ldots,c_M$, and write

$$
C=\sum_i c_i a_i,\qquad
d=M_C,\qquad
\mathcal H_d^p=H^p(S\otimes\Lambda V,M_C)_d.
$$

Here $d$ in a subscript is coefficient degree, while $M_C$ increases coefficient degree by one and exterior degree by $q$. Use $\partial_i=\partial/\partial c_i$ for coefficient differentiation. Every $\mathcal H^p$ is a finite graded $S$-module.

The quadratic relation space is

$$
\mathcal R=\ker\left(\mu:\Lambda^2A\longrightarrow\Lambda^{2q}V\right),
\qquad \mu(a\wedge_A b)=ab.
\tag{1}
$$

The distinction between $\wedge_A$ and the product in $\Lambda V$ matters: $\mathcal R$ includes pairs of overlapping exterior monomials and relations among different decompositions of one $2q$-form.

For $r=\sum_{i<j}r_{ij}a_i\wedge_A a_j$, define

$$
K_r=\sum_{i<j}r_{ij}(M_{a_i}\partial_j-M_{a_j}\partial_i).
\tag{2}
$$

This is independent of the chosen basis: for $a,b\in A$, the defining tensor operation is $K_{a\wedge_A b}=M_a\partial_b-M_b\partial_a$.

## Action theorem

**Theorem.** For every $r\in\mathcal R$, (2) induces an $S$-linear map

$$
\kappa_r:\mathcal H_d^p\longrightarrow\mathcal H_{d-1}^{p+q}.
\tag{3}
$$

The induced maps satisfy

$$
\kappa_r\kappa_s+\kappa_s\kappa_r=0,
\qquad \kappa_r^2=0.
\tag{4}
$$

Consequently $\mathcal H=\bigoplus_p\mathcal H^p$ is a module over the exterior algebra $\Lambda\mathcal R$, in addition to its ordinary $S\otimes\Lambda V$ action. The generator $r$ has exterior degree $q$ and coefficient degree $-1$. For $v\in V$, it also satisfies $\kappa_rM_v+M_v\kappa_r=0$.

**Proof.** Since $q$ is odd, $M_CM_a=-M_aM_C$. Directly,

$$
M_CK_r+K_rM_C
=2M_{\mu(r)}=0.
\tag{5}
$$

Thus $K_r$ carries cycles to cycles and boundaries to boundaries. Equation (3) is therefore defined as a complex-linear map.

For a polynomial cycle $\alpha$, differentiating $C\alpha=0$ gives

$$
a_i\alpha=-C\partial_i\alpha.
\tag{6}
$$

Hence any polynomial-coefficient $q$-form annihilates its cohomology class. For $f\in S$,

$$
K_r(f\alpha)-fK_r\alpha
=\left[\sum_{i<j}r_{ij}
\left(a_i\partial_jf-a_j\partial_if\right)\right]\alpha.
\tag{7}
$$

The right side is a boundary by (6). This proves the asserted $S$-linearity; the operator on the original free complex is not $S$-linear. Finally all constant $q$-form multiplication operators anticommute, whereas all coefficient derivatives commute. Their products in (2) therefore give (4) already on the free complex. The same calculation with $M_v$ proves the last assertion. $\square$

Symmetric tensors give no additional operation. Indeed

$$
[M_C,\partial_i\partial_j]
=-M_{a_i}\partial_j-M_{a_j}\partial_i,
\tag{8}
$$

so their corresponding operators are chain homotopies. The alternating kernel in (1) is exactly the first relation space left after these symmetric homotopies are removed.

Because (3) is $S$-linear, it localizes to the fraction field $F=\operatorname{Frac}S$ and to any coefficient open on which the cohomology bundles are defined. Thus $\kappa_r$ is an actual algebraic map between generic cohomology groups; it is not a choice of connection on kernel sections.

## Constant coefficient operator algebra

The entire construction is contained in one differential graded algebra. Introduce commuting formal variables $\xi_1,\ldots,\xi_M$ and put

$$
\mathscr D=\Lambda V\otimes\mathbb C[\xi_1,\ldots,\xi_M],
\qquad
\delta=-\sum_iM_{a_i}\frac{\partial}{\partial\xi_i}.
\tag{9}
$$

Parity is exterior parity, so $\delta$ is odd and $\delta^2=0$. Realize $\xi_i$ as $\partial_i$ and exterior forms as multiplication operators on $S\otimes\Lambda V$. This realization is a homomorphism of superalgebras, and

$$
[M_C,Q]_{\mathrm{super}}=\delta Q.
\tag{10}
$$

It follows that $H(\mathscr D,\delta)$ acts on universal cohomology by differential operators, with boundaries in $\mathscr D$ acting null-homotopically. If $Q$ has exterior degree $u$ and $\xi$-degree $k$, its action changes $(p,d)$ to $(p+u,d-k)$.

At bidegree $(u,k)=(q,1)$, cycles are the kernel of

$$
A\otimes A\longrightarrow\Lambda^{2q}V,
\qquad a\otimes b\longmapsto ba.
$$

Boundaries from bidegree $(0,2)$ are precisely $\operatorname{Sym}^2A$. Therefore

$$
H(\mathscr D,\delta)_{q,1}\cong\mathcal R.
\tag{11}
$$

The representative of $a\wedge_A b$ can be normalized as $a\xi_b-b\xi_a$; its differential is $2ab$. Equation (11) is the precise sense in which (3) is the complete first relation action. General higher homology classes in (9) need not act $S$-linearly. The $S$-linearity proved above applies to (11) and to the algebra generated by those classes.

There is also a finite-dimensional dual description in every bidegree. Pair $S_d$ with $\mathbb C[\xi]_d$ by evaluation of constant coefficient derivatives at zero, and pair complementary exterior powers by their top product. Up to the fixed exterior sign, $\delta$ is transpose to $M_C$. Thus

$$
H(\mathscr D,\delta)_{N-p,d}
\cong(\mathcal H_d^p)^*.
\tag{12}
$$

Under (12), the action of a class in $H(\mathscr D,\delta)$ is transpose, with the exterior commutation sign, to multiplication by that class in $H(\mathscr D,\delta)$. This identifies the new operation with a concrete multiplication structure on Cartan homology. It adds structure to the vector-space duality; it supplies no vanishing theorem for that multiplication.

## Pairing identity

Let $\alpha$ and $\beta$ be universal cycles of degrees $p$ and $N-p-q$. For every constant $D\in A$, differentiating $C\alpha=0$ and multiplying by $\beta$ gives $D\alpha\beta=0$. This identity also holds for rational cycle sections. Apply the product rule to (2). Since $a_i\alpha\beta=0$ identically, one gets

$$
\operatorname{top}((K_r\alpha)\beta)
+(-1)^p\operatorname{top}(\alpha K_r\beta)=0.
\tag{13}
$$

Over $F$, top-wedge duality is a perfect pairing of cohomology. Thus (13) identifies the transpose of the action in degree $p$ with $(-1)^{p+1}$ times its action in degree $N-p-q$.

At an odd-dimensional endpoint $N=2p+q$, define

$$
B_r([\alpha],[\beta])=\operatorname{top}((\kappa_r[\alpha])[\beta]),
\qquad [\alpha],[\beta]\in H_F^p.
$$

Then

$$
B_r([\beta],[\alpha])=(-1)^{p+1}B_r([\alpha],[\beta]).
\tag{14}
$$

The endpoint relation pairing is symmetric for odd $p$ and alternating for even $p$.

## Uniform nontrivial endpoint

The relation action is not identically zero. This can be proved for an entire symbolic family, without evaluating exterior matrices at finitely many parameters.

Let $N=q+2=2m+1$, so $q=2m-1\ge3$, and fix a volume form. An element $C\in\Lambda^{N-2}V$ defines an alternating bilinear form

$$
b_C(u,v)=\operatorname{top}(Cuv).
\tag{15}
$$

For a generic coefficient, $b_C$ has rank $N-1$. Write $L=\ker b_C$. Then $H_C^1=L$ and $H_C^{N-1}$ is its top-wedge dual line. Since $2q>N$, the map in (1) is zero and $\mathcal R=\Lambda^2A$.

Choose a nonzero rational section $\alpha(C)$ of $L$. For a coefficient direction $D\in A$, let

$$
v_D=\partial_D\alpha\pmod L\in V/L.
$$

Differentiating $b_C(\alpha,w)=0$ for fixed $w$ gives

$$
b_C(v_D,w)=-b_D(\alpha,w).
\tag{16}
$$

The quotient $V/L$ is symplectic for $b_C$. Every functional on $V/L$ can occur as $b_D(\alpha,-)$, because $D\mapsto b_D$ is an isomorphism from $A$ to the alternating forms, after the fixed volume identification. Thus $D\mapsto v_D$ is surjective onto $V/L$.

Using (16) twice gives the exact relation pairing

$$
\begin{aligned}
\operatorname{top}((K_{D\wedge_A E}\alpha)\alpha)
&=b_D(\partial_E\alpha,\alpha)-b_E(\partial_D\alpha,\alpha)\\
&=2b_C(v_D,v_E).
\end{aligned}
\tag{17}
$$

The right side is not identically zero, since $V/L$ is a nonzero symplectic space and (16) is surjective. Consequently

$$
\bigcap_{r\in\mathcal R}\ker
\left(\kappa_r:H_F^1\longrightarrow H_F^{q+1}\right)=0
\qquad(N=q+2).
\tag{18}
$$

These two groups are the permitted zero-index endpoint pair, so (18) is compatible with RC. It establishes that the relation action retains genuine information lost by ordinary $q$-form multiplication, which vanishes on both groups.

## Consequence for the research target

If $\kappa_r:H_F^p\to H_F^{p+q}$ is nonzero and $\chi_{p\bmod q}(N,q)\ne0$, then both groups are nonzero in the same residue. This is an exact certificate that generic RC fails at $(N,q)$. It would suffice to establish nonzero action over the coefficient fraction field; a nonzero specialization of a possibly torsion universal class would not suffice.

Conversely, if RC holds at one pair $(N,q)$, every relation action vanishes on each nonzero-index residue. Under the all-$N$ closed-window consequence, a first relation action can survive only between the two allowed endpoints of an odd dimension, and every product of two such actions is zero on generic cohomology. The endpoint family above shows why blanket vanishing of the relation action would be too strong.

The unresolved direction is detection: a hypothetical off-window class has not been proved to have a nonzero relation image, and a nonzero relation image in a nonzero-index sector has not been constructed. The fact that $\mathcal H$ carries an exterior-algebra action allows the action to be zero on a nonzero summand. Neither (3), its pairing symmetry, nor the operator duality (12) eliminates that possibility. A promising precise continuation is to study multiplication by $H(\mathscr D)_{q,1}$ on the Cartan homology in (12), retaining coefficient torsion and localization throughout.

No new complete RC range is claimed. The contribution is the canonical $S$-linear secondary action, its exact algebra and pairing, and a uniform demonstration that it detects the allowed endpoint pair.
