# Top spin chain closure in every higher body label

Date: 2026-11-01. Status: the actual-row reductions and uniform exclusions below have complete derivations and await independent review. In every higher even body label, the top auxiliary triangle is excluded. Every other top auxiliary three-chain is forced to the single common-factor rooted plane, which is excluded in every label $b\ge4$, including the exact label-four boundary. With the response and adjoint-body theorems, this excludes the entire higher-label projection of a coefficient-rank-at-most-three raw source on a common generic actual-net open, without a shadow bound.

The [entry](../ENTRY.md) was reread in full before this continuation. The argument uses the complete body module and null window, and the exact auxiliary classification in [spin-chain-response.md](spin-chain-response.md). It does not transfer a generic-net shadow floor to an unrelated special net. No finite physical-parameter calculation is used.

## One actual top chain

Put $n=2h\ge8$, and use the same actual spin net $\Omega_*=xF-yH-zE$. Let a highest raw tensor have body coefficient chain

$$
E\gamma=0,\qquad E\beta=\gamma,\qquad E\theta=\beta.
\tag{1}
$$

At auxiliary index $k=1$, its complete coefficient space has representatives

$$
P=b\delta^3+\tfrac12p\delta,
\qquad Q=-\tfrac12\tau\delta,
\qquad R=\delta,
\tag{2}
$$

where $\delta=t_2-t_1$, $\tau=t_1+t_2$, $p=t_1t_2$, and the free parameter is $b=a+1/8$ in the response note. The tensor is $P\gamma+Q\beta+R\theta$.

The parameter $b=0$ is the triangle $\Lambda^2\langle u_0,u_1,u_2\rangle$. The parameter $b=1/6$ is the common-factor plane $u_0\wedge\langle u_1,u_2,u_3\rangle$. All other parameters are retained until their actual body equations exclude them.

Work in a full higher even body channel $M_{s,2c}$, $c\ge2$, at critical degree $d=s+c-1$, or in a full mixture of such channels. The exact binary null window is

$$
\operatorname{Ann}_x(M_{s,2c})_{s+t}
\cong\mathbb C[y,z]_t^{s+1},
\qquad0\le t\le2c.
\tag{3}
$$

Thus $y^3$ is injective on a critical null coefficient for every $c\ge2$, and $y^4$ is injective when $c\ge3$. These ranges are used separately.

## The complete actual row system

The highest raw row gives $x^2\gamma=0$, since $FFP$ is nonzero for every $b$. At the next body weight, the two actual auxiliary outputs give

$$
\begin{cases}
xy\gamma=x^2\beta=0,&b\ne0,\\
x^2\beta=-\dfrac{n-2}{n}xy\gamma,&b=0.
\end{cases}
\tag{4}
$$

The remaining complete rows, obtained by collecting $\delta^3,p\delta,\tau\delta,\delta$, are

$$
\begin{aligned}
&-(n-2)(\tfrac12-3b)xz\gamma
+bn(n-6)y^2\gamma
+\tfrac12n(n-2)xy\beta=0,\\
&-[12b+\tfrac12(n-4)]xz\gamma
+[-24b+\tfrac12(n-2)(n-4)]y^2\gamma\\
&\hspace{25mm}+n(2n-5)xy\beta+n(n-1)x^2\theta=0,\\
&[12b+\tfrac12(n-4)]yz\gamma
-\tfrac12n(n-4)y^2\beta-n(n-1)xy\theta=0,\\
&(1-6b)z^2\gamma-n yz\beta
+n xz\theta+n(n-2)y^2\theta=0.
\end{aligned}
\tag{5}
$$

These are the literal six or seven response rows of (2), not necessary conditions for a substituted matrix. For example,

$$
FFP=bn(n-3)p\delta^3
+[-6b+\tfrac12(n-1)(n-2)]p^2\delta
$$

never vanishes. When $b\ne0$, $FHP$ has a nonzero $\tau\delta^3$ component, whereas $FFQ$ is proportional to $p\tau\delta$; this proves the first alternative in (4). All later equations retain both actual coefficients at their weights.

## The triangle is excluded in every higher label

Set $b=0$. The first row of (5) gives

$$
xy\beta=\frac1n xz\gamma.
\tag{6}
$$

Multiply (6) by $x$ and the second alternative of (4) by $y$. Since $x^2\gamma=0$, their equality forces

$$
y^2(x\gamma)=0.
$$

The vector $x\gamma$ is in the middle-degree null window at relative degree $c$. Its degree after multiplication by $y^2$ is $c+2\le2c$. Thus (3) gives $x\gamma=0$. Equations (4) and (6) then give $x^2\beta=xy\beta=0$; the same window gives $x\beta=0$.

The remaining rows of (5) now include

$$
x^2\theta
=-\frac{(n-2)(n-4)}{2n(n-1)}y^2\gamma,
\tag{7}
$$

$$
xy\theta
=-\frac{n-4}{2(n-1)}y^2\beta
+\frac{n-4}{2n(n-1)}yz\gamma.
\tag{8}
$$

Multiplication of (8) by $x$ gives zero, while multiplication of (7) by $y$ is a nonzero scalar times $y^3\gamma$. The latter vector is nonzero by the full critical null window. This contradiction proves

$$
\boxed{b=0\text{ admits no nonzero highest raw three-chain
in any label }2c\ge4.}
\tag{9}
$$

The proof uses no bound on its quadratic shadow.

## A nontriangle source is forced to the rooted plane

Assume $b\ne0$. Equation (4), followed by the middle-degree null-window injection, gives $x\gamma=0$. The first row of (5) then gives

$$
xy\beta=\alpha y^2\gamma,
\qquad
\alpha=-\frac{2b(n-6)}{n-2}\ne0.
$$

Since $x^2\beta=0$, the full $y$ injection gives

$$
x\beta=\alpha y\gamma.
\tag{10}
$$

Write the next two rows as

$$
x^2\theta=A y^2\gamma,
\qquad
xy\theta=C y^2\beta+B yz\gamma,
\tag{11}
$$

where

$$
\begin{aligned}
A&=-\frac{-24b+(n-2)(n-4)/2+n(2n-5)\alpha}{n(n-1)},\\
C&=-\frac{n-4}{2(n-1)},
\qquad
B=\frac{12b+(n-4)/2}{n(n-1)}.
\end{aligned}
\tag{12}
$$

Multiplying the second equation of (11) by $x$ and the first by $y$ yields

$$
(A-C\alpha)y^3\gamma=0.
$$

The exact scalar difference is

$$
\boxed{A-C\alpha
=\frac{(6b-1)(n-4)(n-2)}{2n(n-1)}.}
\tag{13}
$$

Since $y^3\gamma\ne0$ for every $c\ge2$, one obtains

$$
\boxed{b=\tfrac16.}
\tag{14}
$$

Thus the entire free top family, including every non-rooted parameter, is reduced by actual body multiplication to its single rooted value. This reduction is independent of a general classification of rooted planes.

## Exact rooted body interface

At (14), the coefficients become

$$
\alpha=-\frac{n-6}{3(n-2)},
\qquad C=-\frac{n-4}{2(n-1)},
\qquad B=\frac1{2(n-1)}.
\tag{15}
$$

The full system reduces to

$$
\begin{aligned}
x\gamma&=0,&x\beta&=\alpha y\gamma,\\
x^2\theta&=C\alpha y^2\gamma,
&xy\theta&=C y^2\beta+B yz\gamma,\\
xz\theta+(n-2)y^2\theta&=yz\beta.
\end{aligned}
\tag{16}
$$

There is also an exact linear lift, useful at the short null-window boundary. Set

$$
L=x\theta-C y\beta-B z\gamma.
$$

Equations (16) give $xL=yL=0$. The vector $L$ lies in the middle-degree $x$-annihilator; the full $y$ injection gives $L=0$. Consequently

$$
\boxed{x\theta=C y\beta+B z\gamma.}
\tag{17}
$$

Substituting this into the last row of (16) yields

$$
\boxed{
y^2\theta
=\frac3{2(n-1)}yz\beta
-\frac1{2(n-1)(n-2)}z^2\gamma.}
\tag{18}
$$

All equations are identities in the full critical module and its targets. No coefficient has been divided by $x$ or by a body Lefschetz operator.

## Every label at least six is excluded

Multiply (18) by $x$ and use (10), (17), and (15). Since $C\ne0$, the resulting identity is

$$
\boxed{y^3\beta=\frac2{n-2}y^2z\gamma.}
\tag{19}
$$

Multiplication by $x$ gives $\alpha y^4\gamma=0$. For $c\ge3$, the critical null window extends through the fourth binary power, so $y^4\gamma\ne0$. Because $\alpha\ne0$, this is impossible.

Combining (9) and (14)–(19) proves

$$
\boxed{\text{The top auxiliary index-one family has no nonzero
highest raw rank-three source in any label }b_{\rm body}\ge6.}
\tag{20}
$$

No small-shadow hypothesis is used in this top-family exclusion. All depths and full multiplicities are retained.

## The exact label four boundary

For label four, $c=2$, the first three binary powers used above are within the full window, but the fourth is not. The [complete rooted-body theorem](spin-rooted-body.md) treats exactly the retained equations (1), (15)–(18) in $M_{s,4}$, without extending the window.

The complete critical null module has only two highest lines. They are represented by

$$
\gamma_+=x^sye^4
$$

and, for $s\ge1$,

$$
\gamma_-=(s+3)x^sze^4-2(s+1)x^{s-1}y^2e^4-4x^sye^3f.
$$

The full Cartan source and target matrices give a uniform nonzero residual for each line. For the top line at $s\ge2$, its decisive numerator contains

$$
(n-4)(n+2s+2)(n+2s+4)>0.
$$

For the lower line at $s\ge3$, it contains

$$
5n^2+12ns-14n-60s-60>0.
$$

The actual source boundaries at $s=0,1,2$ are treated with the missing monomial constraints and explicit nonzero rational identities in $n$. The complete matrices, selected determinants, and residuals are recorded in the linked theorem and its symbolic scripts; $n$ remains arbitrary throughout. Thus the rooted source is excluded for every $s\ge0,n\ge8$, including full depth and multiplicity mixtures.

Together with (9) and (20), this proves that the top auxiliary index-one family has no nonzero highest raw rank-three source in any higher even body label $b_{\rm body}\ge4$, without a shadow bound.

## Full higher-label projection theorem

At the fixed spin witness, the completed small-shadow theorem applies in every higher label. A nonempty closed projective rank-at-most-three raw-kernel locus would have a highest tensor point. The rank-two theorem makes its rank exactly three, and the raising-type theorem makes its coefficient space one three-step chain. The same-witness small-shadow exclusion gives $\sigma\ge8$, so the exact response inequality forces $c(K)\le10$.

The [exact response classification](spin-chain-response.md) excludes every interior auxiliary index. The [adjoint-body theorem](spin-adjoint-body.md) excludes the bottom index on the entire critical body. The remaining top family has just been excluded in every higher label. Consequently the fixed spin witness has no nonzero raw source of coefficient rank at most three supported in any complete higher-label block.

Proper projection of the closed projective bad-source incidence gives a nonempty actual-net open with the same exclusion. There are finitely many physical blocks at each fixed $q$, and the same witness works for all of them. Finally, projection of any full raw tensor to a body block and application of an arbitrary multiplicity functional preserve the actual equation and cannot increase coefficient rank. Hence

$$
\boxed{
K_\Omega a=0,\qquad t(a)\le3
\quad\Longrightarrow\quad\operatorname{pr}_{b_{\rm body}\ge4}a=0
\qquad(q\ge9\text{ odd})
}
\tag{21}
$$

on one common nonempty generic actual-net open. No quadratic-shadow hypothesis occurs in (21).

## Remaining scope

The second label two has a shorter window. Neither the triangle proof's middle-degree $y^2$ injection nor the nontriangle proof's critical $y^3$ injection is extended to it. Its full top-family equations remain (4)–(5), with all possible highest coefficients and the free $b$ retained. A special-net source in that remaining channel is not a generic RC counterexample.

The scalar theorem and depth-zero second-label-two injection use their separately established generic opens. Their valid generic intersection does not supply unproved special-net ranks. The positive-depth second-label-two top family, every higher coefficient rank, eta incidence, and the complete corrected differential remain separate obligations. No eta injection, first-wall theorem, or RC conclusion is claimed here.
