# Small-defect symplectic extension

Date: 2026-10-25. Author: Lacia research team. Status: new conditional extension theorem, awaiting independent review. The unit entry was reread in full. No finite parameter instance, enumeration, or numerical rank calculation was used. The Markdown style skill is applied.

This note gives a positive dimension-extension theorem that does not stop at the first wall. In an even dimension sharing a prime factor with $q$, one actual middle coefficient action of corank at most two suffices to construct the next even RC witness. A symplectic power is an allowed first action, and a second actual symplectic power plus the full secondary coefficient complete the extension. The small-corank hypothesis is not proved here; consequently no new RC range is asserted.

## Statement

Let $q\ge3$ be odd, let $N\ge q$ be even, and put

$$
p=\frac{N-q+1}{2},\qquad u=N-p=p+q-1,
\qquad s=\frac{q-1}{2}.
\tag{1}
$$

Assume $\gcd(N,q)>1$. Suppose there are actual coefficients

$$
\beta_0\in\Lambda^q V,\qquad A_0\in\Lambda^{q-1}V,
\qquad \dim V=N,
\tag{2}
$$

such that $\beta_0$ satisfies RC and

$$
\dim\ker\left[A_0:H_{\beta_0}^{p}\longrightarrow H_{\beta_0}^{u}\right]\le2.
\tag{3}
$$

**Theorem.** Generic RC holds in dimension $N+2$.

More precisely, one can choose an old RC coefficient $\beta$, a first multiplier $A$ satisfying (3), a symplectic form $\eta$ on $V$, and an actual odd form $D\in\Lambda^{q-2}V$ such that

$$
F=\beta+xA+y\eta^s+xyD
\in\Lambda^q(V\oplus\langle x,y\rangle)
\tag{4}
$$

satisfies RC. If the witness in (2)–(3) has $A_0=\omega_0^s$ for a symplectic $\omega_0$, then $A$ can also be chosen as a symplectic power, and (4) uses two actual symplectic powers.

The first coefficient and multiplier may be moved into a common nonempty open; the theorem does not assert that every particular witness $\beta_0$ has the additional common-annihilator property proved below.

If the corank in (3) is at most one, the second primary multiplier already removes the entire common kernel, and the secondary coefficient is unnecessary. Corank zero needs no arithmetic hypothesis at all. The case of defect two is where the actual secondary map enters the proof.

## Common radical

For an old coefficient satisfying RC define

$$
\mathcal R_\beta=
\left\{a\in H_\beta^p:
Ba=0\text{ in }H_\beta^u
\text{ for every }B\in\Lambda^{q-1}V\right\}.
\tag{5}
$$

This is the common radical of all actual top-bottom pairings. Products of cycles and even coefficient forms make (5) independent of representatives. It is a subspace of the kernel of every individual primary multiplier, including $A$ and every symplectic power.

**Lemma 1.** On a nonempty full-coefficient open, its dimension $r$ is divisible by

$$
\mathfrak D_{N,q}
=\prod_{\ell\mid\gcd(N,q)}\ell^{v_\ell(N)}.
\tag{6}
$$

The product runs over primes. In particular $\mathfrak D_{N,q}\ge3$ under the theorem's arithmetic hypothesis.

**Proof.** This is an application of the argument in the [generic-defect divisibility theorem](generic-defect-divisibility.md#divisibility-theorem) to an actual submodule, rather than to the full cohomology module. The necessary construction is explicit.

Let $S=\operatorname{Sym}((\Lambda^qV)^*)$, let $\mathcal C$ be the universal coefficient, and write $\mathcal H^j$ for the finitely generated graded $S$-module of universal degree-$j$ cohomology. Define

$$
\mathcal R=
\ker\left[
\mathcal H^p\longrightarrow
(\Lambda^{q-1}V)^*\otimes\mathcal H^u
\right],
\qquad
a\longmapsto(B\mapsto Ba).
\tag{7}
$$

It is a finitely generated graded equivariant $S$-module. After localization at the coefficient fraction field it is exactly (5) for the generic coefficient. On each homogeneous coefficient-degree piece $\mathcal R_d$, the scalar $tI_V$ has weight $p-qd$. The determinant of any finite-dimensional rational $GL_N$ representation is an integral power of $\det V$, so

$$
N\mid(p-qd)\dim\mathcal R_d.
\tag{8}
$$

If $\ell\mid\gcd(N,q)$, equation $2p=N-q+1$ gives $2p\equiv1\pmod\ell$. Since $\ell$ is odd, $v_\ell(p)=0$, and consequently $v_\ell(p-qd)=0$ for every $d$. Equation (8) yields

$$
\ell^{v_\ell(N)}\mid\dim\mathcal R_d
\quad\text{for every }d.
\tag{9}
$$

The Hilbert series of $\mathcal R$ is $P(t)/(1-t)^M$, where $M=\binom Nq$ and $P(t)$ has integral coefficients. Every coefficient of $P$ is an integral combination of the dimensions in (9), while $P(1)=\operatorname{rank}_S\mathcal R=r$. Therefore (6) divides $r$. This proof permits torsion and does not assume reflexivity or saturation. $\square$

The corank witness supplies a full-coefficient open on which $r\le2$: intersect the old RC open with the projection of the nonempty rank open for (3). On its intersection with the generic-rank open in Lemma 1,

$$
0\le r\le2<\mathfrak D_{N,q},
\qquad\text{hence}\qquad
\boxed{\mathcal R_\beta=0.}
\tag{10}
$$

The same argument works within the multiplier family $A=\omega^s$ if (3) was witnessed there. The product of the old RC open and the symplectic-form space is irreducible; a nonempty rank open in that product dominates a nonempty coefficient open.

## Actual second primary

The forms $\eta^s$, with $\eta$ symplectic, span $\Lambda^{2s}V=\Lambda^{q-1}V$. Indeed a linear functional vanishing on all these powers vanishes on powers of every two-form, since symplectic forms form a dense open. Polarization then makes it vanish on products of $s$ two-forms, which span the exterior power. This is also the spanning argument in [moving symplectic separation](moving-symplectic-column-separation.md#divisibility-proof).

Fix $\beta$ satisfying (10) and a first $A$ with

$$
K_0=\ker(A:H_\beta^p\to H_\beta^u),\qquad\dim K_0\le2.
$$

If $K_0\ne0$, choose a nonzero $a\in K_0$. Equation (10) and the spanning fact give a symplectic $\eta$ with $\eta^sa\ne0$. Consequently

$$
K=K_0\cap\ker(\eta^s:H_\beta^p\to H_\beta^u)
\quad\text{satisfies}\quad
\dim K\le1.
\tag{11}
$$

This remains true on a nonempty open of symplectic forms. If $\dim K_0\le1$, the common kernel is zero. No assertion that two unrestricted matrices have independent kernels is used; the second multiplier is an actual symplectic power and its existence follows from the vanishing of the actual common radical.

## Actual secondary repair

Set $B=\eta^s$. The [exact two-variable extension formula](induction-route.md#exact-transfer) applies because $H_\beta^j=0$ below $p$. For each $a\in K$, choose actual representatives and primitives

$$
\beta b=Aa,\qquad\beta c=Ba,
\qquad b,c\in\Lambda^{p-1}V.
$$

Then

$$
H_F^p\cong\ker\kappa_D,
\qquad
\kappa_D(a)=[Da+Ac-Bb]\in H_\beta^{u-1}.
\tag{12}
$$

The lower gap makes this a well-defined linear map on $K$. For fixed $A,B$, write $\kappa_D=\kappa_0+m_D$, where $m_D(a)=[Da]$. The secondary term $\kappa_0$ is retained throughout.

If $K=0$, there is nothing further to prove. If $K$ is a line generated by nonzero $a$, its actual secondary action is nonzero:

$$
\Lambda^{q-2}V\longrightarrow H_\beta^{u-1},
\qquad D\longmapsto Da
\quad\text{is not the zero map}.
\tag{13}
$$

Otherwise every $D$ would annihilate $a$, and so would every product $vD$ with $v\in V$. Such products span $\Lambda^{q-1}V$, placing $a$ in $\mathcal R_\beta$ and contradicting (10).

It follows from (13) that the affine equation $\kappa_0(a)+Da=0$ defines either an empty set or a proper affine subspace of the actual $D$-coefficient space. Outside that set $\kappa_D$ is nonzero on the one-dimensional $K$, hence injective. Equation (12) gives $H_F^p=0$.

The auxiliary-variable filtration preserves vanishing below $p$. Top-wedge duality in dimension $N+2$ now gives

$$
\operatorname{supp}H_F\subseteq[p+1,u+1],
\tag{14}
$$

which is precisely the even-dimensional RC interval. One witness makes the required rank conditions nonempty and open in the full coefficient space $\Lambda^q(V\oplus\langle x,y\rangle)$. Euler indices then determine the specified multiplicities. This proves the theorem.

## Odd endpoint version

There is an equivalent useful sufficient input that does not specify the first multiplier in advance. Assume generic RC in even dimension $N$, still with $\gcd(N,q)>1$. If one actual coefficient $G$ on $N+1$ variables has

$$
H_G^j=0\quad(j<p),\qquad h_G^p\le2,
\tag{15}
$$

then generic RC follows in dimension $N+2$.

To prove this, the conditions in (15) define a nonempty full-coefficient open. Restriction to a fixed $N$-dimensional summand has a nonempty inverse image of the old RC open, and these opens intersect. Write a coefficient in their intersection as $G=\beta+xA$. The one-variable mapping-cone sequence and the old lower gap give

$$
H_G^p\cong\ker(A:H_\beta^p\to H_\beta^u).
\tag{16}
$$

Thus (3) holds and the theorem applies. The endpoint multiplicity need not vanish; two classes suffice under the stated arithmetic condition. This corollary does not assert existence of the endpoint witness (15).

## Scope

The theorem gives an all-dimensional implication with one concrete missing input: a corank-at-most-two primary witness, or equivalently the indicated small odd endpoint witness, at each step where it is to be used. For any fixed odd $q$, the arithmetic hypothesis holds in infinitely many even dimensions. It does not cover all even dimensions by itself, and no general construction meeting the small-corank hypothesis is proved here. In particular it is unavailable at the current first even induction seed $N=3q+1$, because $\gcd(3q+1,q)=1$.

The [shifted almost Lefschetz continuation](shifted-symplectic-transfer-20261025.md) concerns the preceding symplectic power and provides additional control of the middle radical when its hypotheses hold. The present argument does not require that preceding injection; once the middle defect is at most two, the common-radical divisibility, the second actual symplectic power, and the genuine secondary action complete the step automatically.
