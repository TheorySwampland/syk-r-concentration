# Wronskian sections with large reduced-span defect

Date: 2026-10-27. Author: Lacia research team. Status: a uniform geometric counterfamily with exact reduced span, awaiting independent review. The unit entry was read in full. No finite exterior-complex instance, enumeration, or numerical rank calculation was used.

There is no polynomial bound in the ambient linear codimension $r$ for the reduced Plücker-span defect of arbitrary Grassmannian linear sections. The counterfamily below has nonempty positive-dimensional reduced support, and one added linear equation gives excess exactly one while preserving an exponentially large defect in the research dimensions. It does not produce an actual balanced coefficient or column class. The missing actual primitive and cycle constraints remain essential.

The construction uses the usual Wronskian linear projection; see [Huang, Sottile, and Zelenko, *Injectivity of generalized Wronski maps*](https://arxiv.org/abs/1609.06793) for the broader projection framework. All properties needed here are proved directly. In particular, no degree or finiteness theorem for the Wronski map is required.

## Linear coefficient

Let

$$
V=\mathbb C[z]_{<n},\qquad 1\le t<n,
\qquad d=t(n-t),
$$

with ordered basis $1,z,\ldots,z^{n-1}$. For $I=(i_1<\cdots<i_t)$ define

$$
w(I)=\sum_{j=1}^t i_j-\frac{t(t-1)}2,
\qquad
\Delta(I)=\prod_{a<b}(i_b-i_a)\ne0.
\tag{1}
$$

The Wronskian is an alternating multilinear function of its polynomial arguments. It therefore defines a linear map

$$
\mathcal W:\Lambda^tV\longrightarrow\mathbb C[z]_{\le d},
\qquad
\mathcal W(z^{i_1}\wedge\cdots\wedge z^{i_t})
=\Delta(I)z^{w(I)}.
\tag{2}
$$

Indeed, factoring the powers of $z$ from the derivative determinant leaves the determinant of the falling factorials $(i_j)_{a-1}$. These are monic polynomials of successive degrees, so their determinant is the Vandermonde product in (1).

Every integer weight $0\le j\le d$ occurs. The numbers $i_a-(a-1)$ form a nondecreasing sequence between $0$ and $n-t$, whose sum is $w(I)$. Equivalently, the weights index partitions fitting in a $t\times(n-t)$ rectangle.

Write $p_I$ for the corresponding Plücker coordinate. The weight-$j$ coefficient is the nonzero linear form

$$
\ell_j=\sum_{w(I)=j}\Delta(I)p_I.
\tag{3}
$$

Different $\ell_j$ have disjoint coordinate supports. For $1\le s\le d$, define

$$
J_s=\bigcap_{j=0}^{s-1}\ker\ell_j\subset\Lambda^tV,
\qquad
Y_s=\operatorname{Gr}(t,V)\cap\mathbb P(J_s)
\tag{4}
$$

with its scheme-theoretic intersection structure. The ambient vector codimension of $J_s$ is exactly $s$.

## Reduced section

Let $S\in\operatorname{Gr}(t,V)$ and choose its echelon basis with distinct lowest nonzero exponents

$$
0\le a_1<\cdots<a_t\le n-1.
$$

Its pivot Plücker coordinate $p_A$, $A=(a_1,\ldots,a_t)$, is nonzero. Every other nonzero Plücker coordinate $p_I$ satisfies $i_j\ge a_j$ for each $j$. This follows from the ranks of the initial column segments of an echelon matrix. Hence $w(I)\ge w(A)$, with equality only for $I=A$.

There can consequently be no cancellation at the smallest Wronskian weight:

$$
\operatorname{ord}_{z=0}\mathcal W(S)=w(A).
\tag{5}
$$

It follows that the reduced point condition in (4) is exactly

$$
\boxed{\qquad
S\in(Y_s)_{\mathrm{red}}
\quad\Longleftrightarrow\quad
p_I(S)=0\text{ for every }I\text{ with }w(I)<s.
\qquad}
\tag{6}
$$

Set

$$
K_s=\operatorname{span}\{z^{i_1}\wedge\cdots\wedge z^{i_t}:w(I)\ge s\}.
\tag{7}
$$

Equation (6) gives containment of the reduced Plücker span in $\mathbb P(K_s)$. Conversely, every coordinate point in (7) is decomposable and belongs to $Y_s$. Therefore its reduced span is exactly

$$
\boxed{\qquad (J_s)_{\mathrm{dec}}=K_s.\qquad}
\tag{8}
$$

This proves the span statement using actual projective points. It does not identify a homogeneous-ring radical with a projective ideal or discard possible nilpotent structure.

Let $p_{t,n-t}(j)$ be the number of partitions of $j$ in the indicated rectangle, and put

$$
c_s=\sum_{j=0}^{s-1}p_{t,n-t}(j).
$$

The exact defect is

$$
\boxed{\qquad
\delta_s=\dim(J_s/K_s)=c_s-s.
\qquad}
\tag{9}
$$

The reduced dimension is also explicit. The echelon cell with pivot set $A$ has

$$
\sum_{i=1}^t\bigl(n-1-a_i-(t-i)\bigr)=d-w(A)
$$

free coefficients. The cells occurring in (6) have weights at least $s$, and a cell of weight exactly $s$ exists. Thus

$$
\boxed{\qquad \dim(Y_s)_{\mathrm{red}}=d-s.\qquad}
\tag{10}
$$

The base construction is therefore a proper linear section, despite its potentially large reduced-span defect.

## Excess without changing the reduced support

The low-weight coordinate functionals span $K_s^\perp$, of dimension $c_s$. The $s$ equations in (3) span a subspace of that space. Choose $e$ further linear forms

$$
h_1,\ldots,h_e\in K_s^\perp
$$

independent modulo $\langle\ell_0,\ldots,\ell_{s-1}\rangle$, where $0\le e\le c_s-s$, and set

$$
J_{s,e}=J_s\cap\bigcap_{i=1}^e\ker h_i.
\tag{11}
$$

Its ambient codimension is $r=s+e$. Every $h_i$ already vanishes on the reduced support in (6), so the added equations leave that support and its span unchanged. Consequently

$$
\boxed{\qquad
\dim\bigl(\operatorname{Gr}(t,V)\cap\mathbb P(J_{s,e})\bigr)_{\mathrm{red}}=d-s,
\qquad
\delta_{s,e}=c_s-r.
\qquad}
\tag{12}
$$

The geometric excess over the expected dimension $d-r$ is exactly $e$.

For $t,n-t\ge2$ and $s\ge3$, one may take $e=1$ explicitly: weight two has two coordinates, corresponding to the partitions $(2)$ and $(1,1)$. One individual coordinate of that weight is independent of $\ell_2$, which has both nonzero Vandermonde coefficients, and independent of all other $\ell_j$ by weight. This gives an excess-one section with defect $c_s-s-1$.

No assertion that the new equations vanish on the original nonreduced scheme is used. They vanish on its reduced support, which is precisely what preserves (6) and (8). Thus the construction retains the distinction between scheme structure, reduced support, and reduced linear span.

## Research dimension

Now take

$$
t=q-3,\qquad n=3q-2,\qquad q\ge7\text{ odd}.
$$

First choose $s=qt+1$ and $e=1$, so

$$
r=qt+2.
\tag{13}
$$

Every partition in a $t\times q$ rectangle has weight at most $qt<s$. There are $\binom{t+q}{t}$ such partitions, by the lattice-path correspondence. Since this rectangle fits inside the original $t\times(n-t)$ rectangle,

$$
\boxed{\qquad
\delta_{s,1}\ge\binom{t+q}{t}-r
=\binom{2q-3}{q-3}-r.
\qquad}
\tag{14}
$$

The section has excess one, nonempty positive-dimensional reduced support, and rank parameter in the canonical-alignment range $r\le2q(q-3)$.

A slightly larger threshold gives additional room. Choose

$$
s=(q+1)t+1,\qquad e=1,
\qquad r=(q+1)t+2.
\tag{15}
$$

Counting the $t\times(q+1)$ rectangle yields

$$
\boxed{\qquad
\delta_{s,1}\ge\binom{2q-2}{q-3}-r.
\qquad}
\tag{16}
$$

Here $d-s=qt-1>0$ and again $r\le2qt$. Thus the large defect persists for excess-one sections throughout the relevant ambient dimensions and a quadratic rank scale.

Since $t=q-3$ and

$$
\binom{2q-2}{q-3}\ge\binom{2t}{t}
\ge\frac{4^t}{2t+1},
$$

equation (16) is exponential in $q$, while $r$ in (15) is quadratic in $q$. Therefore no fixed polynomial in $r$ can bound the reduced-span defect of arbitrary Grassmannian linear sections, even if one restricts to nonempty positive-dimensional sections with excess exactly one.

## Fixed codimension and actual scope

This family does not give unbounded defect while $r$ is fixed. For fixed $s$, once both rectangle sides are at least $s-1$, the count $c_s$ stabilizes to the number of all partitions of weights below $s$. The construction disproves a polynomial bound in $r$; it does not disprove every possible bound depending only on $r$.

The base sections in (4) are proper, so a scheme-level primitive-extension theorem may still apply to an actual kernel of that form even though its reduced span is small. The augmented sections in (11) have genuine geometric excess and remove that proper-intersection shortcut for a general geometric argument.

Equations (14) and (16) meet or exceed the span defect required numerically by [canonical actual primitive alignment](20261027-hyperplane-incidence-primitive-alignment.md#required-span-defect). This is numerical compatibility only. No $\gamma$, actual $b$, or actual primitive map realizing $J_{s,e}$ is supplied. Actual cycle conditions, annihilator restrictions, or extension of the primitive map may still exclude these sections. The counterfamily shows that such additional principal structure is necessary; a polynomial reduced-span estimate for arbitrary Grassmannian sections cannot supply the missing argument.
