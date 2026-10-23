# Five variable chain criterion

Date: 2026-10-23. Author: Lacia.

Status: an exact alternative row criterion and a uniform capacity calculation, awaiting independent review. The actual principal chain condition and the odd-base column witness remain unproved. This note asserts no additional RC vanishing.

The [unit entry](../ENTRY.md) governs this exploration. The argument uses the [five-variable transfer](five-variable-cubic-extension.md), actual multiplication, and elementary vector-bundle cohomology on a projective line. No finite exterior instance, enumeration, or numerical rank computation is used.

## Actual carrier pencil

Let $q\ge5$ be odd, let $\dim R=3q-2$, and let $\gamma\in\Lambda^qR$ be balanced, meaning that multiplication by $\gamma$ is injective through degree $q-1$. Set

$$
A=H_\gamma^q,\qquad B=H_\gamma^{q+1},
\qquad H_\gamma^{2q-3}=B^*.
$$

Choose two actual even multipliers $D,E\in\Lambda^{q-3}R$. Let $T$ have ordered basis $t_1,\ldots,t_5$, and set

$$
\Delta
=D(t_2t_3t_5+t_1t_3t_4)
-E(t_1t_3t_5+t_1t_2t_4).
\tag{1}
$$

As before, $C=\gamma+\Delta$ is an actual degree-$q$ coefficient on $R\oplus T$, of dimension $3q+3$.

Identify $\Lambda^4T$ with $T^*\otimes\det T$. Up to the harmless common sign from placing the coefficient forms to the right, the row induced by (1) is the alternating block matrix

$$
M=
\begin{pmatrix}
0&K\\
-K^t&0
\end{pmatrix},
\qquad
K=
\begin{pmatrix}
D&0\\
E&D\\
0&E
\end{pmatrix}.
\tag{2}
$$

Every entry in this matrix is its actual map $A\to B^*$. In particular, the notation does not replace exterior multiplication by independently variable linear maps.

Assume $D:A\to B^*$ is injective. The first equation in $K(v_1,v_2)=0$ gives $v_1=0$, and the second gives $v_2=0$. The row kernel is therefore exactly

$$
\boxed{
\ker M=
\left\{
([h_0],[h_1],[h_2],0,0):
D[h_0]+E[h_1]=0,\quad
D[h_1]+E[h_2]=0
\right\}.
}
\tag{3}
$$

The two equations allow separate actual principal boundaries:

$$
Dh_0+Eh_1=\gamma b_0,\qquad
Dh_1+Eh_2=\gamma b_1,
\qquad b_i\in\Lambda^{q-3}R.
\tag{4}
$$

The lower gap makes each $b_i$ unique for fixed cycle representatives. Neither primitive is discarded or assumed to be the other.

## Sufficient chain condition

The following full injection suffices for the row part of the five-variable extension:

$$
\boxed{
J:A^3\longrightarrow(B^*)^2,\qquad
J(h_0,h_1,h_2)
=(Dh_0+Eh_1,\ Dh_1+Eh_2)
\quad\text{is injective}.
}
\tag{5}
$$

The weaker condition needed by the principal-boundary specialization argument is

$$
\boxed{
\begin{gathered}
J([h_0],[h_1],[h_2])=0,\qquad
h_0h_1=h_0h_2=h_1h_2=0\\
\Longrightarrow\quad [h_0]=[h_1]=[h_2]=0.
\end{gathered}
}
\tag{6}
$$

Each product in (6) is an actual exterior product. It is unchanged if a representative is altered by a scalar multiple of $\gamma$, since all $h_i$ are $\gamma$-cycles.

If every nonzero scalar combination of $D,E$ acts injectively on $A$, every nonzero tuple in (3) has coefficient rank exactly three. First, dependence of $[h_0],[h_1]$ and the first equation forces both to vanish; the second equation and injection of $E$ then force $[h_2]=0$. Otherwise $[h_0],[h_1]$ are independent. If $[h_2]$ were in their span $S$, the operator $T:S\to S$ defined by $T[h_0]=[h_1]$ and $T[h_1]=[h_2]$ would satisfy $D|_S=-ET$. A nonzero eigenvector of $T$ over $\mathbb C$ would then lie in the kernel of a nonzero pencil member, a contradiction. Thus the weak condition (6) only needs to exclude rank-three zero-product tuples.

Condition (6), together with injection of $D$, gives an actual witness for the no-product-row open of the full ten-coefficient family. Its openness is the proper projective incidence argument in the [five-variable criterion](five-variable-cubic-extension.md#product-restricted-pair). A nonempty odd-base column-injection open would intersect this row open in the same full irreducible parameter space and imply generic first-wall vanishing.

This construction has only two multiplier coefficients, but its residual is a three-term chain with two equations. It is different from the earlier carrier pencil whose entire residual was one equation in two classes. The [universal pair obstruction at $q=5$](odd-pair-product-obstruction.md#symbolic-threshold) therefore does not by itself obstruct (6). Likewise, the [common-support pair theorem](common-support-pair-obstruction.md) constructs a pair of graph cycles; it does not supply the third compatible cycle required here.

## Exact splitting criterion

Suppose now that every nonzero member of $\langle D,E\rangle$ is injective on $A$. Write

$$
a=\dim A,\qquad b=\dim B.
$$

The actual multiplier pencil defines a vector bundle $\mathcal Q$ on $\mathbb P^1$ by

$$
0\longrightarrow A\otimes\mathcal O(-1)
\xrightarrow{xD+yE}
B^*\otimes\mathcal O
\longrightarrow\mathcal Q
\longrightarrow0.
\tag{7}
$$

The everywhere-injective hypothesis makes the cokernel locally free. It is globally generated, has rank $b-a$ and degree $a$, and therefore splits as

$$
\mathcal Q\cong\bigoplus_{\nu=1}^{b-a}\mathcal O(k_\nu),
\qquad k_\nu\ge0,\qquad
\sum_\nu k_\nu=a.
\tag{8}
$$

Dualize (7), twist by $\mathcal O(1)$, and take cohomology:

$$
B\otimes H^0(\mathcal O(1))
\longrightarrow
A^*\otimes H^0(\mathcal O(2))
\longrightarrow
H^1(\mathcal Q^*(1))
\longrightarrow0.
\tag{9}
$$

In the monomial bases of the degree-one and degree-two binary forms, the first map is exactly the transpose of $J$ in (5), after reversing a binary coordinate if necessary. Hence

$$
\boxed{
\dim\ker J
=h^1(\mathcal Q^*(1))
=\sum_\nu\max(k_\nu-2,0).
}
\tag{10}
$$

In particular, the full chain condition is equivalent to $k_\nu\le2$ for every summand. The analogous twist by $\mathcal O$ shows that the pair row has kernel dimension $\sum_\nu\max(k_\nu-1,0)$. Thus the chain permits degree-two summands that the pair criterion excludes.

The established memberwise multiplier theorems make (7) locally free; they do not bound the $k_\nu$. Controlling these actual splitting degrees is an additional assertion, not a consequence of the absence of a singular member.

## Uniform capacity

Put $m=3q-2$ and $M=\binom mq$. The balanced dimensions are

$$
a=M-\binom m{q-2}-1,\qquad
b=\binom m{q+1}-\binom m{q-3}-m.
\tag{11}
$$

They satisfy

$$
\boxed{
2b-3a
=M\frac{12q^3-49q^2-6q+7}
{2(q+1)(2q-1)(2q+1)}
-6q+7>0
\quad(q\ge5).
}
\tag{12}
$$

For a uniform proof of the inequality, let $r=q-5\ge0$. If $P=12q^3-49q^2-6q+7$ and $d=2(q+1)(2q-1)(2q+1)$, then

$$
5P-d=52r^3+527r^2+1342r+72>0.
$$

Thus $P/d>1/5$. Moreover $m\ge13$ and binomial monotonicity gives

$$
M\ge\binom m3\ge22m>5(2m-3)=5(6q-7).
$$

These inequalities prove (12) on the entire stated range. Equivalently, the necessary splitting capacity $a\le2(b-a)$ holds strictly for every odd $q\ge5$.

There is consequently no dimension obstruction to the full three-term chain in any allowed degree. The actual condition (5), or its weaker product-restricted version (6), remains open. The second independent requirement is still a witness of at most ten actual columns on $H_\gamma^{q+1}$.
