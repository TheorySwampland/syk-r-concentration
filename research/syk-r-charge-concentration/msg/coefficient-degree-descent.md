# Coefficient degree descent

Date: 2026-10-08. Lacia reread the unit entry and fixed definitions, then compared the [Veronese Cramer bound](../work/veronese-bridge.md), [first-layer saturation](../work/veronese-saturation.md), [principal-resolution mechanism](principal-resolution-mechanism.md), and [universal module support test](generic-module-support-reset.md). This is a bounded analytic contribution. No coefficient-rank trial, certificate replay, aggregate edit, or commit was performed.

## Outcome

No bound forcing a generic class to have a polynomial representative of coefficient degree at most $6p-7$, or another useful bound below the archived Cramer bound, was obtained. Two precise shortcuts fail:

* In the **actual universal exterior complex**, constant-coefficient $\mathrm{GL}(V)$-equivariant differentiation cannot produce a nonzero cycle of lower coefficient degree.
* Even for a three-term linear complex with saturated incoming image and reflexive positive-rank homology, cancellation in the determinant line does not give a section in the corresponding degree.

The first assertion is a restriction on specified descent operators, not an impossibility theorem for a degree bound. The second is an explicit abstract counterexample to the determinant-to-section inference, not a counterexample to exterior RC.

## Actual derivative obstruction

Let $W=\Lambda^qV$, $S=\operatorname{Sym}(W^*)$, and $\mathcal C=\sum_Ic_Ie_I$, where $q$ is odd. Write

$$
D=\mathcal C\wedge-:
S_d\otimes\Lambda^pV\longrightarrow S_{d+1}\otimes\Lambda^{p+q}V.
$$

A constant-coefficient differential operator of order $k$ which is $\mathrm{GL}(V)$-equivariant and lowers coefficient degree by $k$ must change physical degree from $p$ to $p-kq$. Indeed, a scalar $tI$ acts on the source with weight $p-qd$; equality with the target weight forces that shift. Thus no such operator can preserve physical degree while lowering coefficient degree.

For $k=1$, the space of allowed symbols is

$$
\operatorname{Hom}_{\mathrm{GL}(V)}
\bigl(\Lambda^qV^*\otimes\Lambda^pV,\Lambda^{p-q}V\bigr),
$$

which is one-dimensional when $q\le p\le N$: equivalently, the full exterior representation $\Lambda^pV$ occurs once in $\Lambda^qV\otimes\Lambda^{p-q}V$, by the exterior coproduct. The resulting operator, up to scale, is

$$
\Delta=\sum_I\partial_{c_I}\,\iota_{e^I}.
\tag{1}
$$

Give coefficient monomials the Fischer inner product, $\langle c^\alpha,c^\beta\rangle=\alpha!\,\delta_{\alpha\beta}$, and exterior monomials their orthonormal inner product. Then $\Delta=D^*$. Consequently, for every polynomial $T$ of the appropriate bidegree,

$$
D\Delta T=0
\quad\Longrightarrow\quad
0=\langle T,D\Delta T\rangle=\|\Delta T\|^2
\quad\Longrightarrow\quad \Delta T=0.
\tag{2}
$$

Thus (1) never produces a nonzero cycle, even accidentally. In particular it kills every harmonic representative of universal cohomology. A boundary already exhibits the failure of cycle preservation: if $\alpha\in\Lambda^rV$ is constant, then

$$
\Delta(\mathcal C\alpha)=\binom{N-r}{q}\alpha,
\qquad
D\Delta(\mathcal C\alpha)=\binom{N-r}{q}\mathcal C\alpha.
\tag{3}
$$

For a monomial $\alpha$, exactly the $q$-subsets disjoint from its support contribute to the first identity; linearity gives the formula generally.

Higher constant-coefficient equivariant differentiation does not replace (1). For $k\ge2$ and $p-kq\ge0$,

$$
\operatorname{Hom}_{\mathrm{GL}(V)}
\bigl(\operatorname{Sym}^k(\Lambda^qV^*)\otimes\Lambda^pV,
\Lambda^{p-kq}V\bigr)=0.
\tag{4}
$$

To check (4), dualize its first factor. A copy of $\Lambda^pV$ in $(\Lambda^qV)^{\otimes k}\otimes\Lambda^{p-kq}V$ is the unique completely alternating tensor. Exchanging two $q$-blocks acts on it by $(-1)^{q^2}=-1$, whereas passage to $\operatorname{Sym}^k(\Lambda^qV)$ requires that exchange to act by $+1$. The copy is therefore removed. If $p-kq<0$, the proposed target is zero already.

Plain directional derivatives avoid equivariance but not the cycle equation. For constant $A,B\in\Lambda^qV$, denote the corresponding coefficient derivatives by $\partial_A,\partial_B$. If $DT=0$, direct differentiation gives

$$
D\partial_AT=-A\wedge T,
$$

and

$$
A\wedge\partial_BT+B\wedge\partial_AT
=-D\partial_A\partial_BT.
\tag{5}
$$

The symmetric derivative combinations in (5) which are automatically cycles are actual incoming boundaries. Taking $B=A$ gives the same conclusion for $A\wedge\partial_AT$. These identities include the incoming quotient; they do not merely test annihilators.

Coefficient-dependent operators, operators with additional representation-valued output, and non-differential existence arguments are not classified by (1)–(5).

## Determinant cancellation obstruction

The possible shortcut was to subtract the known incoming boundary degree from a determinantal kernel certificate, then treat the resulting determinant degree as a bound for the first nonboundary cycle. The following complete example shows the missing step even when homology is reflexive.

Let $R=\mathbb C[x_1,x_2,x_3,x_4]$, with all variables of degree one, and consider degree-zero maps

$$
R(-1)\xrightarrow{\ J\ }R^4\xrightarrow{\ A\ }R(1),
\qquad
J=\begin{pmatrix}x_1\\x_2\\x_3\\x_4\end{pmatrix},
\quad A=\begin{pmatrix}-x_2&x_1&-x_4&x_3\end{pmatrix}.
\tag{6}
$$

The composite is zero. The incoming image is saturated because its four coordinates have greatest common divisor one. Its quotient $Q=R^4/RJ$ is free away from the origin and has depth three at the origin by its displayed length-one free resolution, hence is reflexive. The image of $A$ is the homogeneous maximal ideal, up to grading shift, and is torsion-free. Therefore the depth lemma applied to

$$
0\longrightarrow H\longrightarrow Q\longrightarrow\operatorname{im}A\longrightarrow0,
\qquad H=\ker A/RJ,
$$

shows that $H$ is torsion-free and satisfies $S_2$, so is reflexive. Its generic rank is two.

On $\mathbb P^3$, (6) has an everywhere injective first bundle map and an everywhere surjective last bundle map. The middle cohomology bundle $\widetilde H$ has determinant

$$
\det\widetilde H
=\det\mathcal O^4\otimes
(\det\mathcal O(-1))^{-1}\otimes
(\det\mathcal O(1))^{-1}
\simeq\mathcal O.
\tag{7}
$$

Nevertheless $H_0=0$: a constant vector $u$ satisfying $A(x)u=0$ for every $x$ must be zero. At degree one, the map $R_1^4\to R_2$ induced by $A$ is onto, so

$$
\dim H_1=4\cdot4-10-1=5.
\tag{8}
$$

Thus $\operatorname{indeg}H=1$ despite the degree-zero determinant line. Both incoming and outgoing generic ranks are one, so the tempting subtraction $\operatorname{rank}A-\operatorname{rank}J=0$ fails as a bound on the first nonboundary degree. This is the null-correlation linear monad, but every property used here follows directly from (6).

The example does not have the full physical exterior tensor or its $\mathrm{GL}(V)$ symmetry. Its role is precisely to rule out the deduction from linearity, saturation, reflexivity, and determinant cancellation alone. The archived support test already gives an actual exterior module with delayed onset; (6) addresses the distinct determinant-to-section step without claiming an arbitrary-delay family.

## Remaining bound

If the actual generic cohomology in degree $p$ is nonzero, let $r$ be the generic rank of the outgoing matrix. The archived pivot-minor argument still produces a polynomial cycle of coefficient degree at most $r$ outside the rational incoming image. It does not require saturation for this existence direction. Saturation is needed for the stronger equivalence with vanishing of the entire universal module in the stated first incoming layer.

Combining this fact with accepted result 64 gives only the necessary interval

$$
6p-6\le d_{\min}\le r
$$

for a minimal homogeneous polynomial representative surviving generic localization, under $q\ge5$, $p\ge q$, $N\ge2p+q+1$. Neither the derivative obstruction nor the determinant example shrinks that interval. The principal-resolution Schur numerator remains a rank-dependent expression, and is not repackaged here as degree descent.

An analytic contributor independently checked (1)–(5). This bounded pass supplies no new RC parameter or proof of full RC. Further degree-descent work needs a property of the actual principal multiplication tensor that controls sections themselves; the tested derivative and determinant mechanisms do not provide it.
