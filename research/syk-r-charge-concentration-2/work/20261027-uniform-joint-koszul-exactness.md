# Uniform joint Koszul exactness and compatible descent

Date: 2026-10-27. Author: Lacia.

Status: one nonempty actual coefficient open supports penultimate vector-Koszul exactness in every polynomial degree, a full Cartan-strand vanishing for the literal joint annihilator, and compatible descent in every degree. These results await independent review. The descent retains the first-compatible raw kernel and does not prove its vanishing.

The [unit entry](../ENTRY.md) was reread in full and the Markdown style skill was applied. No finite exterior instance, enumeration, numerical rank calculation, or review of an unchanged theorem is used. The inputs are the established polynomial strong-symbol theorem, fixed-degree joint Koszul vanishing, and actual joint multiplication injection.

## One coefficient open

Put

$$
q=2s+3\ge5,\qquad
\dim W=N=6s+6,\qquad E=\Lambda W,\qquad
D=L^s,\qquad F=E/(D),
$$

$$
Q_{\alpha,\beta}=E/(D,\alpha,\beta),\qquad
(\alpha,\beta)\in\mathcal B=E_{2s+2}\oplus E_{2s+3},
\qquad S=\operatorname{Sym}(W^*),\qquad r=4s+1.
\tag{1}
$$

Let $v$ be the universal vector and $\delta=v\wedge-$. Write

$$
H_d^r(Q)=
\frac{\ker[S_d\otimes Q_r\xrightarrow{\delta}S_{d+1}\otimes Q_{r+1}]}
{\delta(S_{d-1}\otimes Q_{r-1})},
\qquad S_{-1}=0.
\tag{2}
$$

**Theorem.** There is a single nonempty Zariski-open subset $\mathcal O\subset\mathcal B$ such that

$$
\boxed{
H_d^r(Q_{\alpha,\beta})=0
\quad\text{for every }d\ge0
\quad\text{and every }(\alpha,\beta)\in\mathcal O.
}
\tag{3}
$$

The [fixed-degree theorem](20261027-penultimate-koszul-cubic-bridge.md#every-fixed-degree-of-the-joint-quotient) already gives a nonempty open for each prescribed $d$. Its proof retains the actual pair: finitely many vector-deletion injections force the two coefficient lifts to be vector-Koszul, and the penultimate Koszul complex of $F$ is exact. The additional assertion in (3) is that the coefficient open can be chosen independently of $d$.

This uniformity uses a finite module and base change, rather than treating an infinite intersection of opens as open.

## Finite module and base change

First restrict $\mathcal B$ to a nonempty principal open on which the three actual quotient pieces $Q_{r-1},Q_r,Q_{r+1}$ have constant rank and chosen free coordinate presentations. This is possible by localizing at finitely many nonzero minors of their coefficient-image matrices. Let $A$ be the resulting integral coefficient ring and $K=\operatorname{Frac}(A)$.

Over $S_A=A\otimes S$, the actual differential gives a finite free three-term complex

$$
\mathcal C_- = S_A(-1)\otimes_A Q_{r-1}
\xrightarrow{\ a\ }
\mathcal C_0 = S_A\otimes_A Q_r
\xrightarrow{\ b\ }
\mathcal C_+ = S_A(1)\otimes_A Q_{r+1}.
\tag{4}
$$

Its middle homology $\mathcal H=\ker b/\operatorname{im}a$ is a finitely generated graded $S_A$-module. Localization at $K$ is flat. The fixed-degree theorem therefore gives

$$
(\mathcal H\otimes_A K)_d=0\quad(d\ge0),
\qquad \mathcal H\otimes_A K=0.
\tag{5}
$$

There are no negative-degree terms in $\mathcal C_0$. Choose finitely many $S_A$-generators of $\mathcal H$. Each generator becomes zero after inverting all nonzero elements of $A$, so some nonzero element of $A$ kills it. Taking their product gives one $f\ne0$ such that

$$
\mathcal H_f=0.
\tag{6}
$$

It remains to ensure that exactness survives specialization of the coefficient, not merely localization of the universal complex. The module $\mathcal C=\operatorname{coker}b$ is finite over the polynomial ring $S_A$. Generic freeness supplies a further nonzero $g\in A$ for which $\mathcal C_{fg}$ is flat over $A_{fg}$. One elementary way to obtain this localization is to compute a finite module Gröbner basis over $K$, clear the finitely many leading-coefficient and reduction denominators, and use the standard monomials as an $A_{fg}$-basis. No rank bound or instance computation is needed for this existence argument.

Let $\mathcal I=\operatorname{im}b$ after this localization. The sequence

$$
0\longrightarrow\mathcal I\longrightarrow\mathcal C_+
\longrightarrow\mathcal C\longrightarrow0
\tag{7}
$$

has flat middle and right terms over $A_{fg}$, so $\mathcal I$ is flat, and its inclusion in $\mathcal C_+$ remains injective on every coefficient fiber. By (6), the sequence

$$
0\longrightarrow\operatorname{im}a
\longrightarrow\mathcal C_0\longrightarrow\mathcal I
\longrightarrow0
\tag{8}
$$

is exact. Flatness of $\mathcal I$ preserves its exactness on every fiber. The surjection $\mathcal C_-\to\operatorname{im}a$ also stays surjective by right exactness of tensor product. Combining (7)--(8), the specialized complex (4) is exact at its middle for every coefficient in the principal open $fg\ne0$.

Its homogeneous pieces are precisely (2), proving (3). The proof supplies one open for all polynomial degrees and all of their actual vector-Koszul gauges. It does not assert that evaluation at every vector $v$ preserves exactness; that would be a different base change over $S$.

## Literal joint annihilator strand

Define the graded ideal

$$
J_{\alpha,\beta}
=\operatorname{Ann}_E(D,\alpha,\beta)
=\{c\in E:Dc=\alpha c=\beta c=0\}.
\tag{9}
$$

The perfect top-wedge pairing identifies

$$
(J_{\alpha,\beta})_j\cong (Q_{\alpha,\beta})_{N-j}^*.
\tag{10}
$$

The Cartan resolution of the residue field over $E$ has degree-$i$ term $E\otimes\operatorname{Sym}^iW$, with its generators in internal degree $i$. In internal degree $\ell$, tensoring it with $J$ and dualizing gives at its $i$th term

$$
S_i\otimes Q_{N-\ell+i}.
$$

The dual Cartan differential is multiplication by the same universal vector. Consequently

$$
\boxed{
\operatorname{Tor}_i^E(J,\mathbb C)_\ell^*
\cong H_i^{N-\ell+i}(Q).
}
\tag{11}
$$

Putting $\ell=N+i-r=2s+5+i$ in (11) and using (3) gives, on the same single open,

$$
\boxed{
\operatorname{Tor}_i^E(J_{\alpha,\beta},\mathbb C)_{2s+5+i}=0
\qquad(i\ge0).
}
\tag{12}
$$

Since $D$ is injective below degree $2s+4$, the ideal $J$ has no lower-degree component. Equation (12) removes the strand one degree above its earliest possible linear strand. For $i=0$ it recovers the absence of generators in degree $2s+5$; for $i=1$ it excludes minimal quadratic relations in internal degree $2s+6$. It makes no assertion about the remaining generator degrees or higher nonlinear strands.

The module in (9) is a literal ideal in $E=\Lambda W$. It is distinct from $\operatorname{Ann}_{H_\gamma}(D)$ over $\Lambda(W\oplus\mathbb Cz)$. The latter retains the [compulsory nonlinear strand](20261027-level-column-quotient-and-nonlinear-strand.md#exact-nonlinear-strand). The vanishing (12) must not be transferred between these different modules without an exact comparison.

## Compatible descent in every degree

Let $\widehat S=S[\tau]$, and retain the actual homogeneous matrix

$$
\beta_h=\tau\beta-v\alpha,
\qquad
M=(D:E_{2s+3}\xrightarrow{\sim}E_{4s+3})^{-1},
\qquad T_h=\beta_hM\beta_h.
\tag{13}
$$

For $m\ge1$, write

$$
\mathcal Y_m=
\{\chi\in\widehat S_m\otimes E_{2s}:
T_h\chi=0,\ v\chi(0,v)=0\},
\tag{14}
$$

and impose the second infinity condition to define

$$
\mathcal Z_m=
\{\xi\in\mathcal Y_m:
v h_\xi(0,v)=0\},
\qquad h_\xi=-\frac{M(\beta_h\xi)}{\tau}.
\tag{15}
$$

The first infinity condition makes $h_\xi$ polynomial. Intersect the open (3) with the established nonempty open of actual joint multiplication injection

$$
(E_{2s}/\mathbb CD)\oplus E_{2s-1}
\longrightarrow F_{4s+2},\qquad
(u,w)\longmapsto\alpha u+\beta w.
\tag{16}
$$

**Corollary.** On this one nonempty full coefficient open, for every $m\ge2$, multiplication by $\tau$ induces an isomorphism

$$
\boxed{
\frac{\mathcal Y_{m-1}}{\tau D\widehat S_{m-2}}
\xrightarrow[\ \sim\ ]{\ \times\tau\ }
\frac{\mathcal Z_m}{\tau D\widehat S_{m-1}}.
}
\tag{17}
$$

This is the all-degree extension of the [exact cubic sequence](20261027-penultimate-koszul-cubic-bridge.md#canonical-cohomology-map). The degree bookkeeping and the scalar subspaces remain essential.

Indeed, write $\xi=\xi_0(v)+\tau\xi_1(v)+\cdots$, with $\xi_j$ of polynomial degree $m-j$ in $v$. The first infinity condition gives $\xi_0=v\lambda$, where $\lambda$ has degree $m-1$. The second condition and the [polynomial strong-symbol theorem](20261027-polynomial-primitive-symbol-kernel.md) give

$$
vt=\alpha\xi_1+\beta\lambda\quad\text{in }F_{4s+2},
\qquad t\in S_{m-2}\otimes F_{4s+1}.
\tag{18}
$$

The resulting class of $t$ is a vector-Koszul cycle in $Q$. Equation (3) writes it as a boundary, so, with the negative-degree term understood to be zero,

$$
t=vB+\alpha a+\beta b,
\qquad
B\in S_{m-3}\otimes F_{4s},\quad
a\in S_{m-2}\otimes E_{2s-1},\quad
b\in S_{m-2}\otimes E_{2s-2}.
\tag{19}
$$

Multiplying (19) by $v$ and comparing with (18), joint injection (16) gives

$$
\xi_1=va+D c(v),\qquad \lambda=-vb.
\tag{20}
$$

Hence $\xi_0=0$ literally. Subtract the allowed scalar boundary $\tau Dc(v)$, where $c\in S_{m-1}$. Dividing the resulting representative by $\tau$ produces a raw degree-$(m-1)$ kernel whose leading term is $va$, so it lies in $\mathcal Y_{m-1}$. This proves surjectivity in (17).

Conversely, $\chi\in\mathcal Y_{m-1}$ gives $\tau\chi\in\mathcal Z_m$, because $h_{\tau\chi}=\tau h_\chi$ has zero value at infinity. The kernel of the quotient map in (17) is exactly

$$
\mathcal Y_{m-1}\cap D\widehat S_{m-1}
=\tau D\widehat S_{m-2}.
\tag{21}
$$

For a scalar multiple $Df$, the first infinity condition is $vD f(0,v)=0$, so $f$ must be divisible by $\tau$. This proves injectivity and the claimed scalar gauge.

## Remaining obstruction

The uniform statement (3) removes every penultimate joint-quotient cohomology group at once, and (12) expresses that removal as one complete Cartan strand of the literal joint ideal. Equation (17) removes the same cohomological obstruction from compatible data in every degree.

It does not allow repeated division by $\tau$: the resulting space $\mathcal Y_{m-1}$ retains only the first infinity condition. Its second condition can fail. At $m=3$, this is exactly the nonzero possibility isolated by the compatible quadratic normal form. Eliminating that actual residual, or controlling its contribution to the restricted-pencil torsion and projected product, remains necessary for the universal RC problem.
