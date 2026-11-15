# The canonical label-two vector contraction is zero

Date: 2026-11-15. Status: the complete canonical one-site vector contraction and its nonzero scalar Gram are evaluated uniformly. This identifies an exact zero of the positive-depth scalars; it does not supply an injection theorem. Independent review is pending.

The [entry](../ENTRY.md) was read in full. The complete embedding and its canonical normalization are the accepted [primitive next-kernel theorem](primitive-next-embedding.md), and the scalar to be evaluated is the one in [the positive-depth normal](positive-depth-ward-normal.md). No finite physical-parameter enumeration or numerical rank calculation is used.

## Canonical cancellation lemma

Let $S$ be a commutative graded coefficient algebra, let $M$ carry a full graded Frobenius pairing compatible with its $S$ action, and let $U$ carry a nondegenerate symmetric bilinear form. Choose orthonormal coordinates on $U$ and a vector of coefficient polynomials

$$
P=(P_a)\in U\otimes S.
$$

Suppose a parameter space $W$ maps to one body degree by a canonical tensor embedding

$$
Y(w)=\sum_a e_a\otimes P_a\beta_w,
$$

where $\beta_w$ is independent of the auxiliary index $a$. Let $Q=Y^t$ for the actual auxiliary and body bilinear forms. Then every skew auxiliary matrix $A$ satisfies

$$
\boxed{QAY=0.}
\tag{1}
$$

Indeed, for any $v,w\in W$, the contraction is a sum of terms

$$
\sum_{a,b}A_{ab}\,\mathscr F(P_a\beta_v,P_b\beta_w).
$$

Compatibility with coefficient multiplication makes the body factor symmetric in $a,b$: moving the two same-degree polynomials into one slot gives their commuting product $P_aP_b$, with the same fixed graded sign for every pair. The antisymmetry $A_{ab}=-A_{ba}$ therefore cancels the sum. No positivity or nondegeneracy of the restricted Gram is needed for (1).

In a matrix-potential presentation, this is especially literal: the derivatives representing $P_a$ and $P_b$ commute, so their product is symmetric in $a,b$ before any body contraction is performed. The lemma applies to arbitrary parameter vectors $v,w$, rather than only to the diagonal quadratic form.

## Actual primitive endpoint

Take $h\ge2$, $c=1$, and $s=h-1$. The complete next first-factor parameter is

$$
N=R_{2h-1}\oplus R_{2h-3}\oplus\cdots\oplus R_1.
$$

Its actual bottom-spin embedding is fixed by the parameter identity

$$
\Psi\bigl(Q^{h-1}(v\cdot x)\bigr)=-P_h(x)\otimes v,
\qquad v\in\mathbb C^3.
\tag{2}
$$

Thus $R_1$ is the complete canonical parameter summand, not an arbitrary abstract copy with the same character. Auxiliary angular momentum is skew for the invariant form on $R_h$. Applying (1) to (2) proves

$$
\boxed{QJ_{A,i}Y\big|_{R_1}=0,
\qquad \gamma_{h-1}=0
\quad(c=1,s=h-1).}
\tag{3}
$$

The other next-kernel spins differ from one by at least two. The rank-one selection rule therefore also removes every off-diagonal vector block from $R_1$ to the other parameter summands. Consequently the complete one-site vector compression annihilates this actual canonical summand, not merely its diagonal projection.

## Nonzero scalar Gram in fixed normalization

Normalize the coordinates $P_a$ of $P_h$ to be orthonormal spherical harmonics of degree $h$, with unit total sphere measure. The addition identity then gives

$$
\sum_aP_a(x)^2=2h+1
\qquad (Q(x)=1).
$$

For the exact label-two potential

$$
Q^{h-1}(2xx^{\mathsf T}-QI_3),
$$

the complete middle pairing is the one retained in the primitive embedding:

$$
\mathscr F(Y,Z)=\kappa_h\left[
(2h+3)\langle x\cdot Y,x\cdot Z\rangle_{\mathbb S^2}
-(h+1)\langle Y,Z\rangle_{\mathbb S^2}\right],
$$

$$
\kappa_h=2^h(h-1)!(2h+1)!!.
\tag{4}
$$

Substitute (2), sum over the auxiliary coordinate, and use $\langle x_ix_j\rangle_{\mathbb S^2}=\delta_{ij}/3$. With the Euclidean invariant parameter form $v\cdot w$, the scalar Gram is

$$
\begin{aligned}
\langle Y(v),Y(w)\rangle
&=\kappa_h(2h+1)
\left[\frac{2h+3}{3}-(h+1)\right]v\cdot w\\
&=-\frac{\kappa_hh(2h+1)}3v\cdot w.
\end{aligned}
$$

Therefore

$$
\boxed{
QY\big|_{R_1}=\Gamma_{h-1}I,
\qquad
\Gamma_{h-1}=-\frac{2^h(h-1)!(2h+1)!!\,h(2h+1)}3\ne0.
}
\tag{5}
$$

Equations (3) and (5) concern the same actual embedded summand and the same fixed Frobenius normalization. Rescaling the embedding changes both contractions by its square but preserves the zero in (3) and nonzero Gram in (5).

The intertwining identity also gives its exact body-vector and body-Casimir contractions. Since the parameter spin is one and the auxiliary Casimir is $H=h(h+1)$,

$$
\boxed{
QJ_{{\rm b},i}Y=\Gamma_{h-1}J_i^{(1)},
\qquad
Q\mathbf J_{\rm b}^{,2}Y=(H+2)\Gamma_{h-1}I.
}
\tag{6}
$$

For the quadratic identity, expand $(\mathbf J_A+\mathbf J_{\rm b})^2$ on the embedded spin-one parameter and use $Q\mathbf J_A\cdot\mathbf J_{\rm tot}Y=0$, which follows from (3). This keeps the same signed body pairing.

## The complete signed body-spin weight

The canonical parameter has an exact two-spin body support. Its polynomial representative $P_a\otimes v$ lies in $R_h\otimes R_1$, whose body spins are $h+1,h,h-1$. The complete label-two middle relation is $\nabla\mathcal H_{h+1}$ and removes precisely the spin-$h+1$ component. The other body-spin isotypic projections therefore give

$$
Y=\Pi_{h-1}Y+\Pi_hY.
\tag{7}
$$

This statement concerns the actual quotient. Any multiplicity of spin $h-1$ elsewhere in the full middle body remains inside its complete isotypic projector; no choice of a preferred representative or copy is needed.

Define the exact scalar weights by

$$
Q\Pi_LY=w_L I_{R_1}.
$$

Equivariance makes these scalar, and (5)–(7) give the two equations

$$
w_{h-1}+w_h=\Gamma_{h-1},
\qquad
h(h-1)w_{h-1}+h(h+1)w_h
=(H+2)\Gamma_{h-1}.
$$

Their unique solution is

$$
\boxed{
w_{h-1}=-\frac{\Gamma_{h-1}}h>0,
\qquad
w_h=\frac{h+1}{h}\Gamma_{h-1}<0.
}
\tag{8}
$$

Thus opposite Frobenius signs occur in the actual complete one-site kernel, uniformly for every $h\ge2$. This is stronger than the absence of an available positive metric. A scalar Gram of one sign cannot turn these weights into a probability distribution.

The corresponding vector cancellation can also be seen directly from the exact coupled-spin projection. For auxiliary spin $h$, body spin $L$, and parameter spin one, the auxiliary vector has coefficient

$$
\frac{2+H-L(L+1)}4.
$$

It is $(h+1)/2$ on $L=h-1$ and $1/2$ on $L=h$. Consequently the full one-site vector scalar is

$$
\gamma_{h-1}
=\frac{h+1}{2}w_{h-1}+\frac12w_h=0,
\tag{9}
$$

in agreement with the independent commuting-product proof. The positive body-Casimir ratio $Q\mathbf J_{\rm b}^{,2}Y/(QY)=H+2$ exceeds the largest available body eigenvalue $H$, which is another exact witness of the mixed signs.

## A general vanishing complement compression

The intrinsic projected complement $\widehat K_i$ in [the positive-depth Ward theorem](positive-depth-ward-normal.md) is self-transpose in the full middle Frobenius form. For the entire actual next-kernel inclusion at any positive label, therefore,

$$
(Q\widehat K_iY)^t=Q\widehat K_iY.
$$

The parameter representation is $\bigoplus_{a=0}^sR_{h+s-2a}$, with each positive integer spin occurring once. Its distinct spins differ by at least two, so a vector operator has no off-diagonal block. On a single summand the only vector operator is a scalar multiple of angular momentum, which is skew-transpose. Hence

$$
\boxed{Q\widehat K_iY=0}
\tag{10}
$$

on the entire next-kernel parameter. This identity uses the actual inclusion and transpose; it does not evaluate $QJ_{A,i}Y$, because the auxiliary angular momentum has the opposite transpose sign.

## Consequence for the general normal target

In the positive-depth notation $j_a=h+s-2a$, the canonical endpoint has $a=s=h-1$ and $j_a=1$. Its diagonal one-site contribution

$$
g_a(T)=\frac{\gamma_a}{2}
[T(T+1)+j_a(j_a+1)-h(h+1)]
$$

vanishes for every allowed coupling to the external auxiliary spin. Thus a theorem asserting that all positive-label $\gamma_a$ are nonzero, or have one strict sign throughout the entire physical range, is false. The actual primitive endpoint must remain separate in any proposed uniform normal argument.

The proof does not infer any new persistent full-net kernel from this zero. It evaluates the one-site vector compression exactly and leaves the other parameter summands, their actual crossed image intersection, and any normal coupling between distinct total-spin sectors to the full problem.
