# The primitive kernel in a persistent radical envelope

Date: 2026-10-28. Status: the quotient reduction and exact generic column-defect formula below are proved under the stated persistent-type hypothesis. They retain a possibly nonzero common radical and its actual colon-ideal defect. Neither persistence nor the required D rank is proved in general. Independent review is pending.

This note combines [persistent-radical-compression.md](persistent-radical-compression.md) with the actual [primitive colon sequence](radical-primitive-defect.md). It does not assume $P_0=0$ and does not replace the D family by arbitrary matrices.

## Passing through the common radical

Let C be an even-dimensional RC coefficient with two-degree generation. Write

$$
A=H_C^p,\quad J=H_C^{p+1},\quad
t=N-p=p+q-1,\quad G_1=J/(VA),
$$

$$
P_0=\{a\in A:aA=0\text{ literally}\},\qquad
\overline A=A/P_0.
$$

The actual product tensor descends to $\overline A\times\overline A$: changing either lift by $P_0$ changes every product by zero. Its common radical is zero by definition. The actual even forms therefore give the induced family

$$
\overline B:\overline A\longrightarrow\overline A^*.
\tag{1}
$$

For every B,

$$
\ker\overline B=R_B/P_0,
\qquad R_B=\ker(B:A\to A^*).
\tag{2}
$$

Suppose that on a dense open of maximal-rank B coefficients the quotient radical has dimension $\bar r\ge2$ and its nonzero product maps share a common functional:

$$
\bar a\,\bar b=\bar\lambda_B(\bar b)\,\omega_{\bar a},
\qquad
\omega:R_B/P_0\hookrightarrow\Lambda^{2p}V.
\tag{3}
$$

These are actual products of lifts. The persistence hypothesis in (3), including injectivity of its product parameter, is essential.

The proof of the persistent common-functional theorem uses only this product tensor, its zero common radical, and the actual maximal-rank bilinear family. It consequently applies to (1). There is a fixed functional line $\mathbb C\bar\lambda$, and

$$
\overline M=\operatorname{Ann}_{\overline A}(\ker\bar\lambda)
$$

is fixed, has dimension $\bar r+1$, satisfies $\overline M^2=0$, and contains $R_B/P_0$ as the kernel of one scalar functional $\beta_B$.

Let M be its inverse image in A. Then

$$
\boxed{P_0\subseteq M,\qquad
\dim M=\dim R_B+1,\qquad M^2=0.}
\tag{4}
$$

Moreover

$$
\boxed{R_B=\ker(\beta_B:M\to\mathbb C),\qquad
\beta_B|_{P_0}=0.}
\tag{5}
$$

The actual coefficient map

$$
\Lambda^{q-1}V\longrightarrow(M/P_0)^*,\qquad B\longmapsto\beta_B
\tag{6}
$$

is surjective. Indeed the product parameter $M/P_0\to\Lambda^{2p}V$ is injective, and (6) is its transpose under the perfect ambient wedge pairing. Thus the available B coefficients are genuinely all hyperplane functionals on this fixed quotient. This assertion is not made about D.

## The exact defect with the primitive part retained

For a fixed actual D set

$$
K_D=\ker(D|_M),\qquad K_{0,D}=\ker(D|_{P_0}),
\qquad \kappa=\dim K_D,\quad\kappa_0=\dim K_{0,D}.
$$

The projection of $K_D$ to $M/P_0$ has dimension $\kappa-\kappa_0$. For generic independent B, surjectivity (6) says that $\beta_B$ is nonzero on that projection if the projection is nonzero. If the projection is zero, all of $K_D$ already lies in $P_0$ and B vanishes on it.

Therefore the original shared column has the exact generic defect

$$
\boxed{
\dim\bigl(\ker B\cap\ker D\bigr)
=\max\{\kappa-1,\kappa_0\}.}
\tag{7}
$$

To see the two cases explicitly: when $\kappa>\kappa_0$, intersecting $K_D$ with the generic hyperplane in (5) lowers its dimension by one; when $\kappa=\kappa_0$, it lowers it by zero. Both cases give (7). Every common kernel vector lies in M because the full B radical is the hyperplane (5), so no source outside M is omitted.

The ranks of $D|_M$ and $D|_{P_0}$ attain their generic maxima simultaneously on the intersection of two nonempty coefficient opens. Consequently (7) also holds with their generic kernel dimensions for a generic independent pair $(B,D)$.

In particular, within this persistent compression type,

$$
\boxed{
\text{generic column injection}
\iff
D|_{P_0}\text{ is generically injective and }
\dim\ker(D|_M)\le1.}
\tag{8}
$$

The corank-one allowance in (8) concerns D on the fixed actual module M. It is not a bound on the generic B radical or an odd endpoint multiplicity.

## The actual colon-ideal term

Use the notation from the primitive defect theorem:

$$
I=\operatorname{Ann}_E(C),\qquad
K=(C)+E I_p,\qquad
T_D=I/(K+DI).
$$

That theorem gives $(T_D^t)^*\simeq\ker(D:P_0\to G_1^*)$. Since every D sends $P_0$ into $G_1^*$, the primitive kernel in (7) is exactly

$$
\kappa_0=\dim T_D^t.
$$

Thus the persistent-envelope reduction can be written entirely in terms of actual modules:

$$
\boxed{
\dim\ker(B,D)
=\max\left\{
\dim\ker(D|_M)-1,\,
\dim\bigl[I/(K+DI)\bigr]_t
\right\}}
\tag{9}
$$

for the generic coefficient pair under (3).

This formula preserves the primitive failure even when the quotient radical is repaired. A dimension inequality $\dim P_0\le\dim G_1$ alone does not make its second term vanish.

## The higher-codimension frame

The same quotient passage applies to the persistent common-annihilator theorem with codimension h and $\bar r>h$. It gives a fixed quotient envelope $\overline M$ of dimension $\bar r+h$ and its inverse image M in A, with $\dim M=\dim R_B+h$.

For fixed D there is the exact reduction

$$
0\longrightarrow K_{0,D}
\longrightarrow\ker(B,D)
\longrightarrow
\ker\!\left(
\overline B:\pi(K_D)\to H^\perp
\right)
\longrightarrow0,
\tag{10}
$$

where $\pi:M\to M/P_0$ and H is the fixed quotient annihilator. The last map remains the actual coefficient family. Its target has dimension h, but no arbitrary h-row maximal-rank assertion is inserted. The pointwise evaluation-rank hypothesis specified in the persistent-frame note is sufficient to evaluate this last kernel; without it, (10) is the retained obligation.

The general radical need not have the persistent type in (3) or (10). Establishing or classifying that type, controlling the actual D map on M, and eliminating the colon-ideal term remain open.
