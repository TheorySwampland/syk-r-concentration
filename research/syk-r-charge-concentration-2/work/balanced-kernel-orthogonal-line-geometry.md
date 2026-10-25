# Orthogonal kernel bundle and line restriction

Date: 2026-10-25. Author: Lacia.

Status: exact bundle structure and a conditional generation criterion, awaiting independent review. The vector-multiplication kernel of a balanced odd form becomes an orthogonal bundle after twisting by one. Its splitting on each projective line is determined by the actual two-plane quotient kernel. This gives a precise implication from small quotient endpoint corank to the first generator defect of the adjacent even-dimensional cohomology. The required endpoint rank is not established here. No finite exterior instance, enumeration, or numerical rank calculation is used.

## Setup

Let $q\ge7$ be odd, let $\dim V=n=3q-2$, and let $\gamma\in\Lambda^qV$ be balanced. Write

$$
E=\Lambda V,\qquad H=\operatorname{Ann}(\gamma)/(\gamma),
\qquad A=H^q,\qquad B=H^{q+1}.
$$

Fix a volume on $V$. Balancedness gives the isomorphism

$$
\Gamma=\gamma\wedge-:E^{q-1}\xrightarrow{\sim}E^{2q-1}
$$

and hence the nondegenerate symmetric form

$$
g(a,b)=\operatorname{top}(\gamma ab)
\qquad(a,b\in E^{q-1}).
\tag{1}
$$

The symmetry uses the even degree $q-1$. On $\mathbb P(V)$, define the actual kernel bundle

$$
\mathcal K=\ker\bigl(A\otimes\mathcal O\xrightarrow{x}
B\otimes\mathcal O(1)\bigr).
\tag{2}
$$

The construction below proves that its rank is constant. All fibers are principal-cohomology kernels, with the incoming boundary line retained.

## Orthogonal description

Let $\mathcal Q_V$ be the universal quotient of $V\otimes\mathcal O$ by $\mathcal O(-1)$, and put

$$
\mathcal U=\mathcal O(-1)\otimes\Lambda^{q-2}\mathcal Q_V
\subseteq E^{q-1}\otimes\mathcal O.
$$

Its fiber is $U_x=x\Lambda^{q-2}(V/\mathbb Cx)$. The subbundle $\mathcal U$ is isotropic for (1), since products of two of its members have the repeated factor $x$.

**Theorem.** There is a canonical isomorphism

$$
\boxed{
\mathcal K\cong(\mathcal U^\perp/\mathcal U)\otimes\mathcal O(-1),
\qquad
\mathcal K\cong\mathcal K^*\otimes\mathcal O(-2).
}
\tag{3}
$$

In particular, with

$$
k=\binom{n-1}{q-1}-\binom{n-1}{q-2},
$$

one has $\operatorname{rank}\mathcal K=k$ and $c_1(\mathcal K)=-k$ times the hyperplane class.

For the fiber identification, first take a class $[c]\in A$ with $x[c]=0$. There is a vector $v$ with $xc=\gamma v$. Multiplication by $x$ and the lower-degree injection of $\gamma$ give $xv=0$, so $v$ is a scalar multiple of $x$. Adding a scalar multiple of $\gamma$ to $c$ therefore gives a representative of the form $xa$. This representative is unique among representatives annihilated by $x$, since $x\gamma\ne0$.

Its cycle condition is $x\gamma a=0$. By top-degree duality, this is equivalent to $a\in U_x^\perp$. The ambiguity in its primitive $a$ is exactly $U_x$. Multiplication by $x$ thus identifies the fiber with $\mathbb Cx\otimes(U_x^\perp/U_x)$. This construction varies algebraically with $x$ and proves the first isomorphism in (3). The nondegenerate form on the orthogonal quotient proves the second. The rank follows from

$$
\dim E^{q-1}-2\dim U_x
=\binom n{q-1}-2\binom{n-1}{q-2}=k.
$$

## Exact line splitting

For a two-plane $S\subset V$, define

$$
d_S=\dim\ker\left[
(\gamma\bmod S):\Lambda^{q-2}(V/S)
\longrightarrow\Lambda^{2q-2}(V/S)
\right].
\tag{4}
$$

These source and target degrees are complementary in dimension $3q-4$, and their pairing is alternating. The actual [two-factor cycle correspondence](two-factor-cycle-sharpness.md) is retained in (4).

**Theorem.** On the projective line $\mathbb P(S)$,

$$
\boxed{
\mathcal K|_{\mathbb P(S)}
\cong
\mathcal O(-2)^{d_S}
\oplus\mathcal O(-1)^{k-2d_S}
\oplus\mathcal O^{d_S}.
}
\tag{5}
$$

In particular $2d_S\le k$ for every $S$.

The [quadratic kernel presentation](20261025-balanced-quadratic-kernel.md) gives global generation of $\mathcal K(2)$. Also $\mathcal K$ is a subbundle of a trivial bundle. Consequently every summand in its splitting on a projective line has degree between $-2$ and $0$. The self-duality (3) pairs the degree-$0$ and degree-$-2$ summands, so their multiplicities agree.

It remains to identify that multiplicity. A global section of $\mathcal K$ on $\mathbb P(S)$ is a constant class in $A$ annihilated by every vector in $S$. Choose independent $x,y\in S$. If $xc=\alpha\gamma x$ and $yc=\beta\gamma y$, comparison after multiplication by the other vector gives $\alpha=\beta$, because $\gamma xy\ne0$. A single boundary correction therefore produces a unique representative annihilated by both $x$ and $y$. It has the form $xyu$, and its cycle condition is exactly $(\gamma\bmod S)u=0$. This identifies the section space with $\det S\otimes\ker(\gamma\bmod S)$ in (4). Its dimension is $d_S$, proving (5).

The splitting theorem holds for every balanced coefficient and every projective line. It does not assert that the integers $d_S$ are constant as $S$ varies.

## Symmetric quadratic generator

For $u\in H^{2q-2}=A^*$, retain the actual quadratic kernel section

$$
\kappa_u(x)=\left[x\Gamma^{-1}(xu)\right]\in A.
\tag{6}
$$

For $u,v\in A^*$, the cohomology pairing satisfies

$$
\boxed{
\langle v,\kappa_u(x)\rangle
=g\bigl(\Gamma^{-1}(xv),\Gamma^{-1}(xu)\bigr)
=\langle u,\kappa_v(x)\rangle.
}
\tag{7}
$$

Thus the family is symmetric in its two cohomological parameter slots. The map $u\mapsto\kappa_u$ is injective by the quadratic kernel presentation. It follows from (7) that the linear span of all fibers $K_x\subset A$ is the whole of $A$.

There is also an intrinsic description of (6). A constant functional $v\in A^*$ restricts to a section $s_v$ of $\mathcal K^*$. Under the orthogonal identification $\mathcal K^*\cong\mathcal K(2)$, this section is exactly $\kappa_v$. Indeed, for a fiber member $c=xa$ the orthogonal pairing gives

$$
g\bigl(\Gamma^{-1}(xv),a\bigr)
=\operatorname{top}(vxa)=\langle v,c\rangle.
$$

## First generator defect

Fix $[x]\in\mathbb P(V)$ and put $W=V/\mathbb Cx$, $\eta=\gamma\bmod x$, and $M=H_\eta$. The lower map $\eta:E_W^{q-2}\to E_W^{2q-2}$ is injective for every $x$: a kernel vector would give a kernel vector $xu$ for $\Gamma$.

Let $J_x\subseteq A$ be the first-jet span of the embedded kernel bundle: it is generated by its fiber $K_x$ and the first derivatives at $x$ of local sections. The [exact jet-quotient theorem](balanced-kernel-resolution-and-jet-quotient.md) identifies

$$
G_\eta:=M^q/(W M^{q-1})\cong A/J_x.
\tag{8}
$$

The same theorem proves that $M$ is generated in degrees $q-1$ and $q$. Thus $G_\eta=0$ implies generation of all of $M$ by its bottom degree $q-1$.

Let $d_x$ be the generic value of $d_S$ for two-planes $S$ containing $x$. Equivalently, it is the generic degree-$(q-2)$ nullity of $\eta$ on its one-dimensional quotients.

**Conditional criterion.**

$$
\boxed{
d_x=0\Longrightarrow G_\eta=0,
\qquad
d_x\le1\Longrightarrow\dim G_\eta\le1.
}
\tag{9}
$$

For general $d_x$, one also has the coarse estimate

$$
\dim G_\eta\le d_x\binom n2.
\tag{10}
$$

To prove these assertions, let $T=(A/J_x)^*\subseteq A^*$. For each $v\in T$, the section $s_v$ of $\mathcal K^*$ vanishes to order at least two at $x$. On a line $\mathbb P(S)$ through $x$, it therefore lies in

$$
H^0\bigl(\mathcal K^*|_{\mathbb P(S)}(-2x)\bigr),
$$

whose dimension is $d_S$ by (5). At a general point $y$, the values of all such sections span a space of dimension at most $d_x$. The orthogonal identification shows the same for the quadratic vectors $\kappa_v(y)$, $v\in T$.

Consequently, the polynomial submodule generated by these quadratic vectors has generic rank at most $d_x$. If $d_x=0$, every $\kappa_v$ is zero, so injectivity of (6) gives $T=0$.

Suppose $d_x=1$ and $T\ne0$. A rank-one family of homogeneous polynomial vectors of degree two has the form

$$
\kappa_v=f_v\,h
$$

for one primitive homogeneous polynomial vector $h$ and scalar homogeneous polynomials $f_v$. To see this over the polynomial ring, divide one nonzero vector by the greatest common divisor of its components. Every other vector is a rational multiple of the resulting primitive vector; the unique factorization property makes that multiple polynomial. The universal vector equation $y\kappa_v(y)=0$ then implies $yh(y)=0$ in actual cohomology. Hence $h$ belongs to the polynomial kernel module.

That module has no nonzero member in degree zero or one, by the quadratic kernel theorem. Since $\deg h\le2$, it follows that $\deg h=2$ and every $f_v$ is constant. Thus the span of the $\kappa_v$ has dimension at most one. The injectivity in (6) proves the second implication in (9).

For (10), choose a constant projection of $A$ onto a $d_x$-dimensional coordinate space that is injective on the generic fiber of the polynomial submodule just constructed. It is injective on that whole submodule, since a polynomial vector vanishing after projection would vanish over the fraction field. Equation (7) shows that every $\kappa_v$ has zero first jet at $x$. In coordinates with $x=[1:0:\cdots:0]$, its quadratic coefficients therefore involve only the remaining $n-1$ variables. The projection embeds $T$ into $d_x$ copies of this space of quadratics, of dimension $\binom n2$, proving (10).

## Scope

Equations (3) and (5) are unconditional for balanced $\gamma$. The implications (9) retain an additional actual endpoint-rank hypothesis. The two-plane determinant and parity obstruction already shows why nondegeneracy on every two-plane is impossible; the generic-line hypothesis in (9) is weaker and must not be replaced by a statement about all lines.

In particular, a first generator defect of dimension at least two forces $d_x\ge2$. When the alternating matrix in (4) has odd size, it forces $d_x\ge3$. The later [small-defect theorem](secondary-small-defect-closure.md) proves that $\dim G_\eta\le q$ eliminates every higher graded piece of $M/(E_WM^{q-1})$. The subsequent [rank-two theorem](balanced-kernel-rank-two-defect.md) strengthens (9) to $d_x\le2\Longrightarrow\dim G_\eta\le5$, so this larger endpoint range also closes the quadratic secondary obstruction for odd $q\ge7$.

If the first implication of (9) applies, the generator quotient controlling the quadratic secondary prolongation vanishes, since $M$ is then generated by $M^{q-1}$. No unrestricted endpoint rank theorem, higher-prolongation vanishing, or new RC range is proved here.
