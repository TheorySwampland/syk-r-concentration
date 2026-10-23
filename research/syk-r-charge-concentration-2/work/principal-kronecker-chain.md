# Principal obstruction in a length-two chain

Date: 2026-10-23. Author: Lacia research team. Status: an exact kernel sequence retaining the actual principal boundaries, together with an application of the quartic cycle exclusion; no full chain injection is proved. The unit entry was reread in full. No finite exterior instance, numerical rank, or parameter enumeration was used. The Markdown style skill was applied.

The single size-five Kronecker block in the [five-variable chain criterion](five-variable-chain-criterion.md) leaves three cohomology classes satisfying two consecutive relations. Its actual principal kernel has two distinct possible sources: cycles in the ambient chain kernel, and primitive classes in the ambient cokernel that pass a further connecting-map test. The exact sequence below separates them without replacing the multiplier maps by arbitrary linear maps.

## Actual chain module

Let $q\ge5$ be odd, let $\dim R=3q-2$, and write

$$
E=\Lambda R,\qquad \ell=q-3.
$$

Fix a balanced coefficient $\gamma\in E_q$, meaning that multiplication by $\gamma$ is injective through degree $q-1$. Fix linearly independent actual even forms $D,E'\in E_\ell$. The symbol $E'$ denotes a multiplier; $E$ remains the exterior algebra.

Define the graded chain map

$$
J_r:E_r^3\longrightarrow E_{r+\ell}^2,
\qquad
(h_0,h_1,h_2)\longmapsto
(Dh_0+E'h_1,\ Dh_1+E'h_2).
\tag{1}
$$

Let $\mathcal K$ and $\mathcal Q$ be its actual graded kernel and cokernel modules:

$$
\mathcal K_r=\ker J_r,
\qquad
\mathcal Q_d=E_d^2/J_{d-\ell}(E_{d-\ell}^3).
\tag{2}
$$

Negative exterior degrees are zero. The even multipliers commute with $\gamma$, so multiplication by $\gamma$ makes both modules into complexes with differential degree $q$. Linear independence of $D,E'$ gives $\mathcal K_0=0$.

Put $A=H_\gamma^q(E)$ and $B^*=H_\gamma^{2q-3}(E)$. The principal chain map is

$$
\overline J:A^3\longrightarrow(B^*)^2.
$$

A tuple of actual cycles $h_i\in E_q$ represents an element of its kernel precisely when

$$
Dh_0+E'h_1=\gamma a_0,
\qquad
Dh_1+E'h_2=\gamma a_1,
\qquad a_i\in E_\ell.
\tag{3}
$$

The primitive pair $a=(a_0,a_1)$ is unique, because $\gamma$ is injective on $E_\ell$.

## Connecting map

Write

$$
\operatorname{Ann}_\gamma(\mathcal Q_\ell)
=\ker\bigl[\gamma:\mathcal Q_\ell\to\mathcal Q_{q+\ell}\bigr].
$$

There is a canonical linear map

$$
\boxed{\qquad
\Omega:\operatorname{Ann}_\gamma(\mathcal Q_\ell)
\longrightarrow H_\gamma^{2q}(\mathcal K).
\qquad}
\tag{4}
$$

For $[a]$ in its source, choose a representative $a\in E_\ell^2$ and choose $h\in E_q^3$ with

$$
J_qh=\gamma a.
$$

Then define

$$
\Omega([a])=[\gamma h].
\tag{5}
$$

This is well-defined. Commutation with $J$ gives $J_{2q}(\gamma h)=\gamma^2a=0$, so $\gamma h\in\mathcal K_{2q}$, and it is a cycle since $\gamma^2=0$. Changing $h$ by $k\in\mathcal K_q$ changes $\gamma h$ by a boundary in that subcomplex. Changing $a$ by $J_0v$, $v\in\mathbb C^3$, permits the change $h\mapsto h+\gamma v$, which leaves $\gamma h$ unchanged.

No unrestricted choice of an induced cohomology map appears in (4). The actual modules (2), the coefficient $\gamma$, and its actual primitives determine the map.

## Exact principal kernel

The chain kernel fits into the exact sequence

$$
\boxed{\qquad
0\longrightarrow H_\gamma^q(\mathcal K)
\longrightarrow\ker\overline J
\longrightarrow\ker\Omega
\longrightarrow0.
\qquad}
\tag{6}
$$

Since $\mathcal K_0=0$, the first term is the actual cycle space $\ker[\gamma:\mathcal K_q\to\mathcal K_{2q}]$.

To prove (6), send a principal chain class $[h]$ to the class $[a]\in\mathcal Q_\ell$ of its unique primitive in (3). Replacing $h$ by the boundary $h+\gamma v$ replaces $a$ by $a+J_0v$, so the map is well-defined. Its image lies in $\ker\Omega$, because the chosen $h$ is already a cycle.

If $[a]=0$, write $a=J_0v$. Then $h-\gamma v$ is a cycle in $\mathcal K_q$. Conversely, every such cycle defines a principal chain kernel class. The resulting map from $H_\gamma^q(\mathcal K)$ is injective: if $h=\gamma v\in\mathcal K_q$ for $v\in\mathbb C^3$, then $\gamma J_0v=0$; the lower gap and $\mathcal K_0=0$ force $v=0$.

Finally, suppose $\Omega([a])=0$. For a lift $h$ as in (5), there is $k\in\mathcal K_q$ with $\gamma h=\gamma k$. The adjusted lift $h-k$ is a cycle and still satisfies (3). Thus every element of $\ker\Omega$ comes from the principal chain kernel, proving surjectivity and (6).

In particular, an actual sufficient condition for chain injection is

$$
H_\gamma^q(\mathcal K)=0
\quad\text{and}\quad \Omega\text{ injective}.
\tag{7}
$$

A stronger sufficient condition for the second requirement is injection of $\gamma:\mathcal Q_\ell\to\mathcal Q_{q+\ell}$. Neither that injection nor (7) is established here.

## A removed ambient kernel family

The [quartic divisible-cycle theorem](quartic-divisible-cycle-exclusion.md) proves the following positive fact on this same balanced odd base: for any fixed maximal-rank quadric $L\in E_2$, there is a nonempty full coefficient open on which

$$
\boxed{\qquad
\gamma L^2:E_{q-4}\longrightarrow E_{2q}
\quad\text{is injective}.
\qquad}
\tag{8}
$$

This removes a specific genuine family in the first term of (6). Choose actual quadrics $L,M$ and an even form $H\in E_{q-5}$, and specialize

$$
D=HL,\qquad E'=HM.
$$

For every $u\in E_{q-4}$, the tuple

$$
h=(M^2u,\ -LMu,\ L^2u)
\tag{9}
$$

belongs literally to $\mathcal K_q$. All its pairwise products vanish because $u$ has odd degree. Nevertheless, on the coefficient open (8), such a tuple can be a $\gamma$-cycle only when $u=0$: its third component would give $\gamma L^2u=0$.

Thus (8) excludes these polynomial Pfaffian-image zero-product cycles, including the degree-five case where $H$ is a scalar and $u$ is linear. The same theorem supplies a ten-coefficient alternating-matrix specialization with one submaximal Pfaffian equal to $L^2$, excluding its whole polynomial Pfaffian-image cycle family as well.

This does not assert that (9) exhausts $\mathcal K_q$. Exterior multiplication has zero divisors, and a common factor $H$ may create further kernel vectors. The separate obstruction in the quartic note also rules out using a common $H$ with a linear factor as a weak row witness.

## Remaining principal obstruction

Over a polynomial domain, a generic size-five alternating matrix has a kernel generated by its submaximal Pfaffians. For entries of exterior degree $\ell=q-3$, their formal degree $2\ell$ exceeds $q$ when $q\ge7$. That degree observation does not establish the corresponding exactness after evaluation in the exterior algebra, nor does it control the actual principal primitives.

Sequence (6) identifies precisely what remains after the known polynomial Pfaffian family is removed. One must control the actual cycles in the remaining ambient chain kernel and the cokernel primitive classes whose connecting obstruction vanishes. Literal zero-product restrictions on the three cohomology classes may further reduce those spaces, but no such exclusion is proved here. This note supplies no new RC vanishing.
