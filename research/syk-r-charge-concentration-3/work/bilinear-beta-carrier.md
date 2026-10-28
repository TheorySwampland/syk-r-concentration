# The carrier curve of a bilinear beta family

Date: 2026-10-28. Status: the generic beta-row family of rank at least three is classified completely. Its carrier is either fixed or a Grassmannian line with the stated common-factor normal form. The proof is new and has not received a separate independent review. No actual transport or Cartan exclusion is claimed.

The [unit entry](../ENTRY.md) was reread in full. No finite exterior matrix, parameter-instance enumeration, or numerical rank certificate is used.

## Setup and classification

Let $p\ge4$, let $V,K$ be vector spaces over a characteristic-zero field, and let

$$
\lambda_1,\lambda_2:K\longrightarrow\Lambda^pV
$$

be linear. Write

$$
\lambda_{s,t}=s\lambda_1+t\lambda_2.
$$

Assume every $\lambda_{s,t}(k)$ is decomposable or zero, and that the generic column pair $\lambda_1(k),\lambda_2(k)$ is independent. Equivalently, its generic two-dimensional column pencil has minimum shadow $2p-1$.

Suppose that for generic $[s:t]\in\mathbb P^1$, the row image has dimension at least three and is of beta type:

$$
\operatorname{im}\lambda_{s,t}\subseteq\Lambda^pH_{s,t},
\qquad \dim H_{s,t}=p+1.
\tag{1}
$$

The carrier is unique: two independent degree-$p$ forms on a $(p+1)$-space already have supporting hyperplanes whose sum is that whole space.

**Theorem.** There are exactly two possible carrier behaviors.

* The carrier is fixed: $H_{s,t}=H$ generically, and both maps have image in $\Lambda^pH$. Within this fixed space the two linear maps are otherwise unrestricted apart from the stated rank conditions.
* There are fixed spaces
  \[
  R\subset S\subset V,\qquad \dim R=p,\quad\dim S=p+2,
  \]
  and vectors $h_1,h_2$ independent modulo $R$, such that
  \[
  \boxed{H_{s,t}=R\oplus\mathbf k(sh_1+th_2).}
  \tag{2}
  \]
  Fix $0\ne\nu_R\in\Lambda^pR$. There are linear maps
  \[
  \gamma:K\longrightarrow\Lambda^{p-1}R,\qquad
  c_1,c_2:K\longrightarrow\mathbf k
  \]
  with
  \[
  \boxed{
  \lambda_i(k)=h_i\wedge\gamma(k)+c_i(k)\nu_R
  \quad(i=1,2).}
  \tag{3}
  \]
  Here $\operatorname{rank}\gamma\ge2$; the exact remaining row-rank condition is given below.

Thus the possibility that the carriers lie in one fixed $(p+2)$-space but trace a higher-degree curve is excluded. This conclusion uses the linear dependence on $(s,t)$ and the row-rank threshold, not just pairwise adjacency of carriers.

## Extension of the carrier across exceptional rows

Work first over an algebraic closure. The carrier on the generic row open is algebraic: it is the span of all $(p-1)$-fold contractions of the row image. These contractions form a matrix linear in $(s,t)$ with generic image dimension $p+1$. Its image therefore defines a rational map

$$
\mathbb P^1\dashrightarrow\operatorname{Gr}(p+1,V).
$$

The Grassmannian is proper and the parameter curve is smooth, so this map extends over every exceptional parameter. Pulling back its tautological bundle gives a rank-$(p+1)$ subbundle

$$
\mathcal H\subset V\otimes\mathcal O_{\mathbb P^1}.
\tag{4}
$$

The original linear pencil is a bundle map

$$
K\otimes\mathcal O\longrightarrow
\Lambda^pV\otimes\mathcal O(1).
$$

On a dense open it takes values in $\Lambda^p\mathcal H(1)$. Since the quotient by this subbundle is locally free, the projected map vanishes identically. Hence every pencil column is a global section of

$$
\boxed{\Lambda^p\mathcal H(1).}
\tag{5}
$$

This factorization holds even at rows where the original row rank drops. No constant-rank assumption at those parameters is made.

## The section bound forces carrier degree at most one

By the splitting theorem on $\mathbb P^1$, write

$$
\mathcal H=\bigoplus_{j=1}^{p+1}\mathcal O(-a_j),
\qquad a_j\ge0,\qquad A=\sum_j a_j.
\tag{6}
$$

The inequalities $a_j\ge0$ follow because $\mathcal H$ is a subbundle of a trivial bundle. The number $A$ is the Plücker degree of its carrier curve.

Its degree-$p$ exterior power has

$$
\Lambda^p\mathcal H(1)
=\bigoplus_{j=1}^{p+1}\mathcal O(1-A+a_j).
\tag{7}
$$

A summand can receive a nonzero global section only if $a_j\ge A-1$. At any point, all global sections of a line summand contribute at most one dimension. Therefore generic row rank at least three requires at least three such indices. Since the $a_j$ are nonnegative,

$$
A\ge3(A-1),
$$

so $A\le1$. More generally, generic row rank $r\ge2$ gives $A\le r/(r-1)$; the threshold $r\ge3$ is exactly what removes degree two.

If $A=0$, every $a_j=0$. The inclusion of $\mathcal H\simeq\mathcal O^{p+1}$ into $V\otimes\mathcal O$ is a constant matrix, so the carrier is fixed.

If $A=1$, the splitting is

$$
\boxed{\mathcal H\simeq R\otimes\mathcal O\oplus\mathcal O(-1),
\qquad \dim R=p.}
\tag{8}
$$

The constant part of the inclusion gives one fixed subspace $R\subset V$. The remaining column is a linear vector $sh_1+th_2$. Its image modulo $R$ must be nonzero at every point because (4) is a subbundle. Thus $h_1,h_2$ are independent modulo $R$. Their span together with $R$ is a fixed $(p+2)$-space $S$, and (2) follows.

This proves both the fixed and moving carrier alternatives without invoking any classification of uniform bundles beyond splitting on the parameter line.

## The same splitting gives the full bilinear normal form

For (8), the exterior-power bundle in (5) is

$$
\Lambda^p\mathcal H(1)
\simeq
\Lambda^pR\otimes\mathcal O(1)
\ \oplus\
\Lambda^{p-1}R\otimes\mathcal O.
\tag{9}
$$

Its first summand supplies a scalar linear polynomial in $(s,t)$ times $\nu_R$. Its second supplies a constant coefficient in $\Lambda^{p-1}R$, multiplied by the moving vector $sh_1+th_2$. Thus every column has the unique expression, relative to the chosen splitting,

$$
\lambda_{s,t}(k)
=(sh_1+th_2)\wedge\gamma(k)
+(sc_1(k)+tc_2(k))\nu_R.
$$

Linearity in $k$ gives exactly (3). In particular the same $\gamma$ occurs in both original maps. A separate pointwise proportionality assumption, or a coefficient-dependent rescaling of $\gamma$, is unnecessary.

The choice of the complementary $\mathcal O(-1)$ summand is not canonical. Replacing $h_i$ by $h_i+r_i$ with $r_i\in R$ changes the scalar terms by the corresponding $r_i\wedge\gamma(k)$ multiple of $\nu_R$. This is the ordinary change of the displayed normal form, not a new geometric case.

Let $g=\operatorname{rank}\gamma$ and $c_{s,t}=sc_1+tc_2$. At a fixed row the two displayed exterior components are independent, so

$$
\operatorname{rank}\lambda_{s,t}
=g+\epsilon_{s,t},
\qquad
\epsilon_{s,t}=
\begin{cases}
1,&c_{s,t}|_{\ker\gamma}\ne0,\\
0,&c_{s,t}|_{\ker\gamma}=0.
\end{cases}
\tag{10}
$$

Thus $g=0$ or $1$ cannot satisfy generic row rank at least three. If $g=2$, that hypothesis requires generic $\epsilon_{s,t}=1$; if $g\ge3$, it is automatic.

For generic $k$ with $\gamma(k)\ne0$, the two columns are independent: modulo $\Lambda^pR$, their components are the independent classes of $h_1,h_2$ tensored with $\gamma(k)$. Every element of $\Lambda^{p-1}R$ is decomposable, and $\nu_R$ is divisible by that $(p-1)$-form. Consequently the column pencil in (3) has the common factor $\gamma(k)$ and has shadow $2p-1$, as required. If $\gamma(k)=0$, its two columns are proportional to $\nu_R$, which is an allowed exceptional column.

Conversely, every normal form (3) satisfying (10) has the stipulated generic beta-row rank and column geometry. Each row lies in the top-minus-one exterior power of (2), so every one of its forms is decomposable.

## Why rank two would permit a higher carrier curve

The rank-three hypothesis is essential to the degree argument. A uniform symbolic example is obtained from a fixed $(p-1)$-space $R_0$, with volume $\rho$, and four independent complementary vectors $e_1,e_2,f_1,f_2$. Set

$$
h_1(s,t)=se_1+tf_1,\qquad
h_2(s,t)=se_2+tf_2,
$$

and take the row image

$$
\rho\wedge\langle h_1(s,t),h_2(s,t)\rangle.
$$

It has rank two, every column pencil is decomposable, and its carrier bundle is
$R_0\otimes\mathcal O\oplus\mathcal O(-1)^2$, of Plücker degree two. This illustrates precisely the possibility removed by the third independent row direction; it is not a counterexample to the theorem.

## Field and application boundary

The construction is intrinsic over the coefficient field: the carrier is recovered from contractions, and the fixed part is $H^0(\mathcal H)$. The splitting and the resulting fixed flag can be taken over that field; no choice of unrelated secant endpoints is involved. The parameters in (3) may therefore depend arbitrarily on the actual coefficients, while remaining fixed with respect to $(s,t)$.

The theorem classifies only the generic beta-row case of the bilinear Grassmannian map. It does not assert that an arbitrary row family is beta, nor does it impose the actual endpoint or Cartan equations. In particular, the moving normal form (3) is a genuine geometric alternative and is not eliminated here.
