# Vertex vanishing for the weight-two Wronskian augmentation

Date: 2026-10-27. Author: Lacia research team. Status: a uniform Cohen–Macaulay calculation for the explicit excess-one Wronskian family, awaiting independent review. The unit entry was read in full. No finite exterior-complex instance, enumeration, or numerical rank calculation was used.

The explicit weight-two augmentation in [the reduced-span counterfamily](20261027-wronskian-reduced-span-counterfamily.md) has no irrelevant torsion, in any degree. Its exponentially large reduced-span defect is therefore entirely different from the vertex defect required by [scheme primitive alignment](20261027-scheme-primitive-alignment-and-vertex-defect.md). This result concerns that specified augmentation; it does not assert positive depth for arbitrary added equations or arbitrary Grassmannian linear sections.

## Statement

Let

$$
V=\mathbb C[z]_{<n},\qquad G=\operatorname{Gr}(t,V),
\qquad d=t(n-t),\qquad t\ge2,\quad n-t\ge3,
$$

and let $A$ be the homogeneous Plücker coordinate ring of $G$. For $I=(i_1<\cdots<i_t)$, use the weight and Wronskian coefficient

$$
w(I)=\sum_{a=1}^t i_a-\frac{t(t-1)}2,
\qquad
\ell_j=\sum_{w(I)=j}\Delta(I)p_I,
\qquad
\Delta(I)=\prod_{a<b}(i_b-i_a)\ne0.
\tag{1}
$$

There are exactly two weight-two coordinates. Choose either one as $h$, and put

$$
B_{s,h}=A/(\ell_0,\ldots,\ell_{s-1},h),
\qquad 3\le s\le d.
\tag{2}
$$

**Theorem.** The ring $B_{s,h}$ is Cohen–Macaulay of dimension $d-s+1$. In particular, for its irrelevant ideal $\mathfrak m$,

$$
\boxed{
H^0_{\mathfrak m}(B_{s,h})=0,
\qquad
\dim H^0_{\mathfrak m}(B_{s,h})_1=0.
}
\tag{3}
$$

Consequently, the homogeneous ideal in (2) is already saturated. The section can still have nonreduced projective structure and a smaller reduced linear span.

## Coordinate quotient

Index Plücker coordinates also by partitions $\lambda$ in the $t\times(n-t)$ rectangle, with $|\lambda|=w(I)$. Order partitions by inclusion. For a partition $\lambda$, let $\Omega_\lambda$ be the Schubert variety whose surviving coordinates are $p_\mu$ with $\mu\supseteq\lambda$. Thus $\Omega_\lambda$ has codimension $|\lambda|$ in $G$.

We use the standard monomial basis for Grassmannian Schubert coordinate rings and the arithmetic Cohen–Macaulay property of a Schubert variety. These classical inputs are treated in [Lakshmibai and Brown, *The Grassmannian Variety*, Chapters 5–6](https://link.springer.com/book/10.1007/978-1-4939-3082-1). The union and depth arguments below are specific to (2).

For an order ideal $D$ of partitions, the ideal $(p_\mu:\mu\in D)$ has a vector-space basis consisting of the standard monomials having at least one factor in $D$. Indeed, the usual straightening rule ensures that straightening a product with such a factor retains a factor in $D$. Conversely, every displayed standard monomial belongs to the coordinate ideal. In particular, standard monomials

$$
p_{\mu_1}\cdots p_{\mu_a},\qquad
\mu_1\subseteq\cdots\subseteq\mu_a,
\tag{4}
$$

with every $\mu_i\notin D$ form a basis of the quotient.

Define

$$
C_3=A/(p_\mu:|\mu|<3).
\tag{5}
$$

The weight-zero and weight-one coordinates are unique. The linear form $\ell_2$ has nonzero coefficients on both weight-two coordinates. Therefore

$$
(\ell_0,\ell_1,\ell_2,h)
=(p_\mu:|\mu|<3),
\qquad
B_{s,h}=C_3/(\ell_3,\ldots,\ell_{s-1}).
\tag{6}
$$

There is an equality of homogeneous ideals, not just of reduced projective supports,

$$
(p_\mu:|\mu|<3)
=\bigcap_{|\lambda|=3} I(\Omega_\lambda).
\tag{7}
$$

To verify it, use the common standard monomial basis. A standard monomial in (4) is outside the left-hand ideal exactly when $|\mu_1|\ge3$. This is equivalent to the existence of a size-three partition $\lambda\subseteq\mu_1$. In that case every factor is allowed on $\Omega_\lambda$, so the monomial is outside at least one ideal on the right. Otherwise it belongs to all those ideals. Equality of the spanned basis subsets proves (7).

Thus $C_3$ is the homogeneous coordinate ring of the reduced Schubert union

$$
Z_3=\Omega_{(3)}\cup\Omega_{(2,1)}\cup\Omega_{(1,1,1)},
\tag{8}
$$

with the last component omitted when $t=2$. Its components have cone dimension $d-2$.

## Depth of the union

The standard monomial description also gives the scheme identity

$$
\Omega_\lambda\cap\Omega_\mu
=\Omega_{\lambda\vee\mu},
\tag{9}
$$

where $\lambda\vee\mu$ is the rowwise maximum. Moreover, sums and intersections of these coordinate ideals distribute: each is spanned by a subset of the same standard monomial basis. This verifies the scheme structures in the following gluing argument.

First,

$$
\Omega_{(3)}\cap\Omega_{(2,1)}=\Omega_{(3,1)}.
\tag{10}
$$

The two component rings are Cohen–Macaulay of dimension $d-2$, and their intersection ring is Cohen–Macaulay of dimension $d-3$. Apply the depth lemma to

$$
0\longrightarrow A/(I\cap J)
\longrightarrow A/I\oplus A/J
\longrightarrow A/(I+J)
\longrightarrow0.
\tag{11}
$$

It follows that the homogeneous coordinate ring of $\Omega_{(3)}\cup\Omega_{(2,1)}$ is Cohen–Macaulay of dimension $d-2$.

If $t\ge3$, then

$$
\begin{aligned}
\Omega_{(1,1,1)}\cap\Omega_{(2,1)}&=\Omega_{(2,1,1)},\\
\Omega_{(1,1,1)}\cap\Omega_{(3)}&=\Omega_{(3,1,1)}
\subseteq\Omega_{(2,1,1)}.
\end{aligned}
\tag{12}
$$

By the distributivity just established, the intersection of $\Omega_{(1,1,1)}$ with the preceding union is scheme-theoretically $\Omega_{(2,1,1)}$. Its cone ring is Cohen–Macaulay of dimension $d-3$. A second application of (11) proves

$$
\boxed{C_3\text{ is Cohen–Macaulay of dimension }d-2.}
\tag{13}
$$

This proof uses only the displayed two or three components. It requires no assertion that an arbitrary Schubert union is Cohen–Macaulay.

## Regular Wronskian tail

For $3\le k\le s$, let

$$
C_k'=C_3/(\ell_3,\ldots,\ell_{k-1}).
\tag{14}
$$

Its reduced projective support consists exactly of the Grassmannian points with every coordinate of weight less than $k$ equal to zero. To see this, choose an echelon basis of a point with lowest exponents $a_1<\cdots<a_t$. Its pivot Plücker coordinate is the unique nonzero coordinate of minimum weight. Hence its Wronskian has order $w(a_1,\ldots,a_t)$ at zero. Vanishing of the initial Wronskian coefficients is equivalent to that minimum weight being at least $k$.

The echelon cell with pivot weight $j$ has dimension $d-j$. Cells of every weight $0\le j\le d$ occur. Consequently,

$$
\dim\operatorname{Proj}C_k'=d-k,
\qquad
\dim C_k'=d-k+1.
\tag{15}
$$

Every successive form in (14) therefore lowers dimension by exactly one. Starting with the equidimensional Cohen–Macaulay ring $C_3$, it is a nonzerodivisor: a zerodivisor in such a ring would belong to a minimal associated prime and would leave a component of full dimension. Inductively the successive quotients remain equidimensional and Cohen–Macaulay. Thus $\ell_3,\ldots,\ell_{s-1}$ is a regular sequence on $C_3$, proving the dimension and Cohen–Macaulay assertions for $B_{s,h}$.

Because $s\le d$, that dimension is positive. Positive depth at the irrelevant ideal gives (3), including degree one. All quotient ideals in this argument retain their original scheme structure; the reduced-support calculation is used only to establish the dimensions in (15).

## Research consequence

In the research dimensions

$$
t=q-3,\qquad n=3q-2,\qquad d=t(2q+1),
$$

the two choices

$$
s=qt+1\quad\text{or}\quad s=(q+1)t+1,
\qquad r=s+1,
\tag{16}
$$

from the reduced-span counterfamily satisfy $3\le s\le d$. Their reduced-span defects obey the previously proved exponential lower bounds, while their degree-one vertex defects are exactly zero. For $q\ge5$, their codimensions also satisfy $r\le t(q+3)=q^2-9$.

In particular, when $q\ge7$, these specified kernels cannot occur as the kernel of a nonzero actual column class in the balanced, cycle-free setting of scheme primitive alignment: such a class would require

$$
0=\dim H^0_{\mathfrak m}(B_{s,h})_1
\ge\binom{2q-3}{q-3}-r>0.
\tag{17}
$$

The positivity in (17) can also be seen directly. Write $t=q-3\ge4$, so the larger codimension is $r=t(t+4)+2$. The binomial coefficient $\binom{2t+3}{t}$ counts all partitions in a $t\times(t+3)$ rectangle, hence at least the partitions in a $t\times3$ rectangle. Therefore

$$
\binom{2t+3}{t}\ge\binom{t+3}{3}
>t(t+4)+2\qquad(t\ge4),
\tag{18}
$$

where the last difference is $(t^3-13t-6)/6>0$. This is a uniform counting inequality, with no finite exterior instance involved.

The conclusion isolates the remaining question: an arbitrary hidden linear equation may behave differently, but the natural explicit excess-one augmentation that already gives a large reduced-span defect still has no vertex defect available for an actual primitive.
