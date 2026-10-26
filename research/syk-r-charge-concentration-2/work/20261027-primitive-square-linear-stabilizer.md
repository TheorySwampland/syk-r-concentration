# Linear stabilizer of the primitive square map

Date: 2026-10-27. Author: Lacia research team.

Status: for $p\ge3$, the coordinate quadratic-form operators of the actual primitive square map have scalar common commutant. Its linear fiber-preserving group is exactly $\{I,-I\}$, so there is no nonzero linear infinitesimal fiber symmetry. Dominance remains unproved; these statements do not exclude a nonlinear moving kernel.

The [unit entry](../ENTRY.md) was reread in full. No finite instance, enumeration, or numerical rank computation is used. The map is the actual tensor from the [primitive deletion criterion](20261027-primitive-deletion-square-map.md).

## Coordinate form

Let $m=3p-1$, $p\ge3$, and

$$
T=\mathbb C[z_1,\ldots,z_m]/(z_i^2),\qquad
\ell=\sum_i z_i,\qquad f=\sum_i\partial_i,
\qquad V=P_p(T)=\ker(f|_{T_p}).
$$

For a subset $I\subset[m]$ of size $2p$, write $J=[m]\setminus I$, so $|J|=p-1$. Let $\operatorname{res}_I$ set the variables in $J$ to zero. The coordinate bilinear form of $q(h)=h^2$ is

$$
B_I(h,k)=\operatorname{top}_I\bigl((\operatorname{res}_Ih)(\operatorname{res}_Ik)\bigr).
\tag{1}
$$

Thus the coefficient of $z_I$ in $q(h)$ is $B_I(h,h)$.

## Restriction image and radical

The exact restriction image is

$$
\boxed{\operatorname{res}_I V=\ker(f_I^p:T_p(T_I)\to\mathbb C).}
\tag{2}
$$

For necessity, a harmonic multilinear representative is invariant under simultaneous translation of all variables. Hence

$$
h(\mathbf1_I)=h(-\mathbf1_J)=0,
$$

since $h$ has degree $p>|J|$. This is precisely the vanishing of $f_I^p\operatorname{res}_Ih$.

Conversely, if $g\in T_p(T_I)$ satisfies $f_I^pg=0$, the explicit extension

$$
h=\sum_{r=0}^{p-1}
\frac{(-1)^r(p-1-r)!}{r!(p-1)!}
\ell_J^r f_I^r g
\tag{3}
$$

is harmonic and restricts to $g$. Indeed, the consecutive terms cancel under $f_I+f_J$, using $f_J\ell_J^{r+1}=(r+1)(p-1-r)\ell_J^r$; the final term is zero by the hypothesis on $g$.

The top pairing on the middle degree $T_p(T_I)$ is nondegenerate. Its orthogonal complement to $\ell_I^p$ is the space in (2), while $\operatorname{top}_I(\ell_I^{2p})=(2p)!\ne0$. The restriction of the pairing to that complement is therefore nondegenerate. Consequently

$$
\boxed{
\operatorname{rad}B_I=\ker(\operatorname{res}_I|_V),
\qquad \operatorname{rank}B_I=\binom{2p}{p}-1.
}
\tag{4}
$$

## Recovery of coefficient lines

For a $p$-subset $S$, let $e_S\in V^*$ extract the coefficient of $z_S$. Put

$$
K_I=\ker(\operatorname{res}_I|_V),\qquad
R_I=\operatorname{ann}_{V^*}(K_I).
$$

Then

$$
\boxed{
\bigcap_{\substack{I\supset S\\|I|=2p}}R_I=\mathbb C e_S.
}
\tag{5}
$$

Equivalently, the sum of the corresponding $K_I$ is $\ker e_S$. To prove this, use the spanning family of harmonic products of $p$ differences on disjoint pairs, as established in the [Boolean harmonic basis argument](gaudin-quotient-power-rank.md#level-property).

A matching product whose $z_S$ coefficient vanishes has a pair wholly outside $S$. Otherwise every one of its $p$ disjoint pairs would meet the $p$-set $S$ exactly once. Choose $J\subset S^c$ of size $p-1$ containing that outside pair. This is possible because $p-1\ge2$. The product vanishes on $I=[m]\setminus J$, and so belongs to one of the required $K_I$.

It remains to span the coefficient-zero hyperplane by these matching products. Orient every matching transversal to $S$ as

$$
\prod_{a\in S}(z_a-z_{\phi(a)}),
\qquad \phi:S\hookrightarrow S^c;
$$

its $z_S$ coefficient is $1$. All such products are congruent modulo the span of nontransversal matching products. Replacing an unused outside partner gives a difference with an outside pair. Swapping two partners uses

$$
(z_a-z_b)(z_c-z_d)-(z_a-z_d)(z_c-z_b)
=(z_a-z_c)(z_b-z_d),
\tag{6}
$$

where $a,c\in S$ and $b,d\notin S$. Partner replacements and swaps connect any two injections $\phi$. Thus any linear combination with zero $z_S$ coefficient lies in the asserted span. This proves (5).

There is also exactly one linear relation among the coefficient functionals with support inside a fixed $I$:

$$
\sum_{\substack{S\subset I\\|S|=p}}e_S=0.
\tag{7}
$$

Existence and uniqueness both follow from the codimension-one restriction image (2).

## Scalar commutant

Equip the real harmonic space with the standard coefficient inner product, and complexify its bilinear form. The Boolean Lefschetz identity gives

$$
\frac{(-1)^p}{(p-1)!}\operatorname{top}_T(\ell^{p-1}hk)
=\langle h,k\rangle
=(-1)^p\sum_{|I|=2p}B_I(h,k).
\tag{8}
$$

For example, the first equality follows from the complement identity $S\ell^{p-1}h=(-1)^p(p-1)!h$ for primitive $h$. Let $S_I\in\operatorname{End}(V)$ represent $B_I$ in this inner product. These operators are self-adjoint and satisfy $\sum_I S_I=(-1)^pI$.

Suppose $D$ commutes with every $S_I$. By (4), it preserves every $K_I$. Its dual therefore preserves every $R_I$ and, by (5), every coefficient line $\mathbb C e_S$. Write $D^*e_S=\lambda_S e_S$. Applying $D^*$ to the unique relation (7) forces $\lambda_S$ to be constant over all $p$-subsets of $I$. Any two $p$-subsets have union contained in some $2p$-subset, so all these eigenvalues agree. The coefficient functionals span $V^*$, proving

$$
\boxed{\{D:[D,S_I]=0\text{ for every }I\}=\mathbb C I.}
\tag{9}
$$

## Linear fiber symmetry

Let $g\in\operatorname{GL}(V)$ satisfy $q(gh)=q(h)$ for every $h$. Polarization gives $g^*S_Ig=S_I$ for all $I$. Summing and using (8) gives $g^*g=I$, hence $g$ commutes with all $S_I$. Equation (9) then yields

$$
\boxed{\{g\in\operatorname{GL}(V):q\circ g=q\}=\{I,-I\}.}
\tag{10}
$$

Likewise, a fixed linear operator $D$ satisfying $h(Dh)=0$ for every $h\in V$ must be zero. Differentiation gives $D^*S_I+S_ID=0$; its sum makes $D$ skew-adjoint, after which (9) applies.

These statements concern symmetries fixing the output pointwise. Permutations of the variables also permute the output coordinates and are not such symmetries. The proof uses $p\ge3$ in (5); it makes no assertion about the remaining $p=2$ case. Scalar commutant and absence of linear infinitesimal symmetry do not prove dominance: a hypothetical generic kernel of $k\mapsto hk$ may vary nonlinearly with $h$.
