# Invariant nilpotent pair obstruction

Date: 2026-10-23. Author: Lacia research team.

Status: a uniform representation-theoretic obstruction to a special pair-row construction, awaiting independent review. The unit [entry](../ENTRY.md) was read in full. No finite character decomposition, exterior-instance enumeration, or numerical rank computation was used.

The [five-variable extension](five-variable-cubic-extension.md#product-restricted-pair) asks for a pair of even multipliers whose row kernel contains no nonzero pair with zero exterior product. For an invariant odd coefficient, the natural multiplier family coming from the principal $\mathfrak{sl}_2$ contains pencils that cannot satisfy this condition. The obstruction below retains actual cycles and a literal row equation.

## Setup

Let

$$
q=2s+3\ge5,\qquad n=3q-3,
\qquad R=\operatorname{Sym}^n\mathbb C^2,
\qquad \dim R=n+1=3q-2.
$$

The irreducible module $R$ has an invariant nondegenerate symmetric form. Identifying skew endomorphisms with bivectors embeds

$$
\mathfrak{sl}_2\cong\operatorname{Sym}^2\mathbb C^2
\hookrightarrow\Lambda^2R,
\qquad X\longmapsto\eta_X.
$$

Let $\gamma\in\Lambda^qR$ be any $\operatorname{SL}_2$-invariant form. In particular, this includes the invariant Vandermonde coefficient when its accepted balanced injection is imposed. The argument does not require balanced injection.

Let $\mathcal F_s\subset\Lambda^{2s}R$ be the image of $\operatorname{Sym}^s(\mathfrak{sl}_2)$ under exterior multiplication. It contains every pure multiplier $\eta_X^s$.

## Statement

**Theorem.** Fix a nonzero nilpotent $e\in\mathfrak{sl}_2$ and put $D=\eta_e^s$. For every $F\in\mathcal F_s$, there are actual degree-$q$ forms $h_1,h_2$, with $[h_1]\ne0$ in $H_\gamma^q$, such that

$$
\boxed{
\gamma h_1=\gamma h_2=0,
\qquad D h_2=Fh_1,
\qquad h_1h_2=0.
}
\tag{1}
$$

The row equation in (1) holds in $\Lambda R$, before passing to a principal quotient. Consequently no multiplier pencil containing a nonzero nilpotent power can satisfy the product-restricted pair criterion at this invariant coefficient.

For $q=5$, this excludes every pair chosen from the entire three-dimensional quadratic space $\eta(\mathfrak{sl}_2)$. For larger $q$, it excludes pencils meeting the curve of nilpotent powers; it makes no assertion about every pencil in $\mathcal F_s$ or about collective column separation.

## Highest-weight window

Choose the standard Cartan element so that $e$ has weight $2$. Let $v_0,\ldots,v_n$ be a weight basis of $R$, with $v_i$ of weight $n-2i$. Put

$$
\lambda_A=q(n-q+1)=2q(q-1),
\qquad t=2s=q-3,
\qquad \lambda_B=(2q-3)(q+1)=\lambda_A+t.
$$

Define the ambient weight windows

$$
U_r=(\Lambda^qR)_{\lambda_A-2r},
\qquad
V_r=(\Lambda^{2q-3}R)_{\lambda_B-2r},
\qquad 0\le r\le t.
\tag{2}
$$

Both spaces have dimension $p(r)$, the unrestricted partition number of $r$:

$$
\boxed{\qquad \dim U_r=\dim V_r=p(r).\qquad}
\tag{3}
$$

Indeed, a basis monomial $v_{i_1}\cdots v_{i_k}$, with $i_1<\cdots<i_k$, has weight deficit

$$
r=\sum_{j=1}^k\bigl(i_j-(j-1)\bigr)
$$

from the highest weight of $\Lambda^kR$. Such monomials are counted by partitions fitting a $k\times(n-k+1)$ rectangle. For $k=q$, its sides are $q$ and $2q-2$; for $k=2q-3$, they are $2q-3$ and $q+1$. Since $r\le q-3$, neither rectangle imposes a restriction. This proves (3) uniformly, without decomposing any finite example into irreducibles.

The bivector $\eta_e$ has rank $3q-3$. In fact, the nilpotent $e$ acts on $R$ in one Jordan block, so its rank is $n$; identification using the invariant metric preserves rank. Put $j=(3q-3)/2=3s+3$. A rank-$2j$ bivector on the $(2j+1)$-space $R$ has a symplectic support and one unused direction. Since

$$
q+s=j,
$$

ordinary symplectic Lefschetz injection on the two unused-direction sectors gives

$$
D:\Lambda^qR\hookrightarrow\Lambda^{2q-3}R.
\tag{4}
$$

The multiplier $D$ has weight $t$. It therefore maps $U_r$ into $V_r$. Combining (3) and (4), each restriction is an isomorphism:

$$
\boxed{\qquad D:U_r\xrightarrow{\ \sim\ }V_r
\quad(0\le r\le t).\qquad}
\tag{5}
$$

## Literal cycle and product

Let

$$
h_1=v_0v_1\cdots v_{q-1}\in U_0.
$$

Every weight of $\mathcal F_s$ lies between $-t$ and $t$, in increments of two. Therefore

$$
Fh_1\in\bigoplus_{r=0}^tV_r.
$$

Use (5) to define its unique preimage

$$
h_2\in\bigoplus_{r=0}^tU_r,
\qquad Dh_2=Fh_1.
\tag{6}
$$

The highest weight of $\Lambda^{2q}R$ is

$$
\lambda_{m out}=2q(q-2).
$$

Every weight in the source window is at least

$$
\lambda_A-2t=\lambda_{m out}+6.
\tag{7}
$$

Because $\gamma$ is invariant, its multiplication preserves Cartan weight. Equation (7) makes $\gamma h_1=\gamma h_2=0$ literally. The degree-$q$ boundary is $\mathbb C\gamma$, of weight zero, whereas this entire window has positive weight. In particular $[h_1]\ne0$, and any nonzero $h_2$ also represents a nonzero class.

Finally every weight in $h_1h_2$ is at least $2\lambda_A-2t$. This exceeds the highest weight of its ambient target $\Lambda^{2q}R$, since

$$
2\lambda_A-2t-\lambda_{m out}
=2q^2-2q+6>0.
$$

Thus $h_1h_2=0$ literally. This proves all of (1). The argument uses ambient Lefschetz injection and the high-weight cycle window, not a generic-coefficient open assumed to contain $\gamma$.

## Pencil consequence

The property of having a nonzero zero-product pair in a row kernel is unchanged by an invertible scalar change of its two multipliers and the corresponding inverse change of source components. Since degree $q$ is odd, the exterior product of the transformed pair is multiplied by a nonzero determinant factor. Therefore (1) obstructs an entire two-dimensional multiplier pencil whenever that pencil contains one nilpotent power.

At $q=5$, one has $s=1$ and $\mathcal F_1=\eta(\mathfrak{sl}_2)$. The projective nilpotent locus is the conic defined by the Killing quadratic. Every projective line in $\mathbb P(\mathfrak{sl}_2)\cong\mathbb P^2$ meets this conic over $\mathbb C$. Hence every independent pair from this quadratic net has the obstruction. A dependent pair already has a zero-product rank-one row kernel.

For $s>1$, a general multiplier pencil need not meet the curve $[X]\mapsto[\eta_X^s]$ restricted to nilpotent $X$. The theorem therefore does not discard semisimple pairs, the full polynomial multiplier family, other balanced coefficients, or the five-variable construction itself. It identifies a uniform obstruction to a natural invariant specialization.

## High-weight column restriction

The same invariant specialization has a positive column statement, but it covers only a specified highest-weight range. Put

$$
B=H_\gamma^{q+1},\qquad A^*=H_\gamma^{2q-2},
$$

and let $f_-$ be the opposite nilpotent, of weight $-2$. The bivector $\eta_{f_-}$ is symplectic on $H=\langle v_1,\ldots,v_n\rangle$ and has no $v_0$ component. For each $0\le r<q$, its actual column map satisfies

$$
\boxed{\qquad
\eta_{f_-}^s:B_{\lambda_B-2r}
\hookrightarrow(A^*)_{\lambda_A-2r}.
\qquad}
\tag{8}
$$

To prove this, every degree-$(q+1)$ basis monomial of weight deficit $r<q$ contains $v_0$: avoiding $v_0$ already costs deficit $q+1$. Thus its ambient weight space lies in $v_0\Lambda^qH$. Since $q+s=n/2$, multiplication by $\eta_{f_-}^s$ is a middle Lefschetz isomorphism on $\Lambda^qH$ and is injective on this source space.

These source weights are actual cycles. The highest weight of the outgoing space $\Lambda^{2q+1}R$ is $\lambda_B-4q$, strictly below them. The incoming boundary $\gamma R$ has highest weight at most $n$, also strictly below them. After multiplication, the weight is $\lambda_A-2r$, whereas the target boundary $\gamma\Lambda^{q-2}R$ has highest weight at most $\lambda_A-2q$. Hence no nonzero image in this range becomes a boundary. This proves (8) while preserving the actual coefficient.

In particular, the common column kernel for the full family $\mathcal F_s$ has no irreducible constituent of highest weight greater than $\lambda_B-2q$. That kernel is $\operatorname{SL}_2$-invariant; the highest vector of any such constituent would contradict (8).

There is a more explicit statement on the unique top constituent $B_{\rm top}\cong\operatorname{Sym}^{\lambda_B}\mathbb C^2$. Two opposite nilpotent columns jointly separate this entire constituent. Indeed, the coefficient module $\mathcal F_s$ has highest weight $t=2s$, occurring once. Since the entire target has highest weight at most $\lambda_A=\lambda_B-t$, only that coefficient constituent can act on $B_{\rm top}$, and its image lies in the unique top target constituent $\operatorname{Sym}^{\lambda_A}\mathbb C^2$. Its equivariant coupling is nonzero by (8). The unique lowest Clebsch–Gordan coupling is the order-$t$ contraction of binary forms. Consequently the two nilpotent columns restrict, up to nonzero scalars and choice of binary coordinates, to $\partial_x^t$ and $\partial_y^t$ on degree-$\lambda_B$ binary forms. Their common kernel is zero, because a monomial killed by both would have both exponents below $t$, whereas $\lambda_B>2t-2$.

This verifies the highest column channel rather than excluding the invariant construction by a parity argument. It gives no bound on the lower constituents of the common column kernel and does not yet provide the required ten-column witness on all of $B$.
