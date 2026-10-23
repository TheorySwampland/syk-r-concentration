# Row injectivity for a corank-two symplectic power

Date: 2026-10-23. Author: Lacia research team.

Status: uniform theoretical deduction, not independently reviewed. The unit entry was reread in full. No finite parameter instance, numerical rank computation, or enumeration was used.

This note extends [symplectic row injectivity](symplectic-row-injectivity.md) to two-forms with a two-dimensional kernel. It also identifies an obstruction to obtaining a four-dimensional multiplier space from decomposable perturbations. It does not establish the required four-term row injection.

## Statement

Let $q\ge5$ be odd and set

\[
s=\frac{q-3}{2},\qquad m=3q-1=6s+8.
\]

Fix a two-form $\eta\in\Lambda^2W$ of rank $m-2$, where $\dim W=m$, and put $D=\eta^s$.

**Theorem.** For a generic $\beta\in\Lambda^qW$,

\[
\boxed{\quad
Dh\in\beta\Lambda^{q-3}W
\quad\Longrightarrow\quad h\in\mathbb C\beta.
\quad}
\tag{1}
\]

In particular $D:H_\beta^q\to H_\beta^{2q-3}$ is injective. The bad coefficient locus has codimension strictly greater than

\[
\frac{13}{24}\operatorname{Cat}_{s+4}+1,
\qquad
\operatorname{Cat}_r=\frac1{r+1}\binom{2r}{r}.
\tag{2}
\]

The same conclusions hold simultaneously on a nonempty coefficient open for any fixed algebraic family of at most three parameters of two-forms of rank at least $m-2$, throughout odd $q\ge5$. For odd $q\ge7$, they hold simultaneously for every two-form of rank at least $m-2$.

All coefficient opens can be intersected with the accepted lower-gap open. The boundary in (1) is the actual principal boundary.

## Quotient decomposition

Write $W=H\oplus\langle x,y\rangle$, where $\dim H=6s+6=3q-3$, and $\eta$ is symplectic on $H$. Its symplectic rank is $n_0=3s+3$. Let $P_H^k$ denote the primitive degree-$k$ representation on $H$.

On each radical-degree summand of $\Lambda^qW$, multiplication by $D$ is multiplication by $\eta^s$ on $\Lambda^{q-a}H$, for $0\le a\le2$. It is injective because $q-a+s\le n_0$. Thus

\[
D:\Lambda^qW\longrightarrow\Lambda^{2q-3}W
\quad\text{is injective}.
\tag{3}
\]

Let $\mathcal Q=\Lambda H/(D)$. Its top nonzero degree is $n_0+s-1=2q-4$. The source of multiplication by $\beta$ in the quotient $\Lambda W/(D)$ has the decomposition

\[
\begin{aligned}
b&=b_0+xb_x+yb_y+xyb_2,\\
\mathcal B_0&=\Lambda^{q-3}H/\mathbb CD
=\bigoplus_{j=1}^s\eta^{s-j}P_H^{2j},\\
\mathcal B_1&=\Lambda^{q-4}H
=\bigoplus_{j=0}^{s-1}\eta^{s-1-j}P_H^{2j+1},\\
\mathcal B_2&=\Lambda^{q-5}H
=\bigoplus_{j=0}^{s-1}\eta^{s-1-j}P_H^{2j}.
\end{aligned}
\tag{4}
\]

Here $b_x,b_y\in\mathcal B_1$ and $b_2\in\mathcal B_2$. The target radical-degree-one summands are copies of

\[
\mathcal T_1=\mathcal Q^{2q-4}
=\eta^{s-1}P_H^{q+1}.
\tag{5}
\]

The target radical-degree-two summand $\mathcal Q^{2q-5}$ contains

\[
\mathcal T_2=\eta^{s-1}P_H^q.
\tag{6}
\]

For $s\ge2$ it also contains $\eta^{s-2}P_H^{q+2}$, which will not be needed. Formula (6) is valid also when $s=1$.

Restrict the coefficient to the linear subspace

\[
\beta=\beta_0+x\gamma,
\qquad
\beta_0\in\mathcal A=P_H^q,
\qquad
\gamma\in\mathcal G=P_H^{q-1}.
\tag{7}
\]

The radical-degree-zero target is zero. The remaining quotient equations $[\beta b]=0$ are

\[
\begin{aligned}
[\gamma b_0-\beta_0b_x]&=0\quad\text{in }\mathcal T_1,\\
[\beta_0b_y]&=0\quad\text{in }\mathcal T_1,\\
[\beta_0b_2+\gamma b_y]&=0\quad\text{in }\mathcal Q^{2q-5}.
\end{aligned}
\tag{8}
\]

It suffices that both maps

\[
\begin{aligned}
\mathcal B_0\oplus\mathcal B_1&\longrightarrow\mathcal T_1,
&(b_0,b_1)&\longmapsto[\gamma b_0-\beta_0b_1],\\
\mathcal B_2&\longrightarrow\mathcal T_2,
&b_2&\longmapsto\operatorname{pr}_{\mathcal T_2}(\beta_0b_2)
\end{aligned}
\tag{9}
\]

be injective. The first then also makes the second equation of (8) force $b_y=0$; the last equation is handled by the second map in (9).

## Irreducible coupling and rank

The same primitive-complement argument as in [the symplectic theorem](symplectic-row-injectivity.md#nonzero-block-and-minimum-rank) gives a common rank bound for the tensors in (9). The details for all three coupling types are recorded here.

For the $\mathcal G\otimes\mathcal B_0$ coupling, take $b_0=\eta^{s-j}e_1\cdots e_{2j}$, with $1\le j\le s$. Use coefficient vectors $f_J\alpha$, where $|J|=j-1$ and

\[
\alpha\in P^{q-j}\!\left(\mathbb C^{2(n_0-2j)}\right).
\]

They lie in $\mathcal G$. The map to $\mathcal T_1$ is equivariant for the complementary symplectic group and nonzero on a highest exterior monomial, so it is injective on this irreducible primitive representation. Distinct $J$ have independent torus weights. Writing $t=s-j$, its complementary symplectic rank and primitive degree are $s+3+2t$ and $s+3+t$. Wedge multiplication by $t$ independent isotropic vectors embeds $P^{s+3}(\mathbb C^{2s+6})$ into this representation. Its dimension is $\operatorname{Cat}_{s+4}$.

For the $\mathcal A\otimes\mathcal B_1$ coupling, take $b_1=\eta^{s-1-j}e_1\cdots e_{2j+1}$, with $0\le j\le s-1$. Use $|J|=j$ and

\[
\alpha\in P^{q-j}\!\left(\mathbb C^{2(n_0-2j-1)}\right).
\]

Again the coefficient $f_J\alpha$ is primitive and the projected map is nonzero and equivariant. With $t=s-1-j$, the complementary rank and degree are $s+4+2t$ and $s+4+t$. This contains a primitive representation of dimension $\operatorname{Cat}_{s+5}$, hence at least $\operatorname{Cat}_{s+4}$.

For the $\mathcal A\otimes\mathcal B_2$ coupling, take $b_2=\eta^{s-1-j}e_1\cdots e_{2j}$, with $0\le j\le s-1$. Use $|J|=j$ and

\[
\alpha\in P^{q-j}\!\left(\mathbb C^{2(n_0-2j)}\right).
\]

The projection to $\mathcal T_2$ is nonzero. To see it on a highest exterior monomial, put $\gamma'=e_{\{1,\ldots,2j\}\setminus J}e_T$, of degree $q$. The product is a nonzero signed multiple of

\[
\eta^{s-1-j}\Bigl(\prod_{i\in J}e_if_i\Bigr)\gamma'.
\]

Its inner product with $\eta^{s-1}\gamma'\in\mathcal T_2$ is nonzero: their common exterior monomials have coefficients of one sign after removing the common exterior-order sign. Equivariance then gives injection of the whole complementary primitive representation. With $t=s-1-j$, that representation has rank $s+5+2t$ and degree $s+4+t$, and contains $P^{s+4}(\mathbb C^{2s+8})$ after adjoining $t$ isotropic vectors. Its dimension is at least $\operatorname{Cat}_{s+5}$.

In each case the primitive summands in the coefficient $b$-slot are inequivalent. Any nonzero $b$ degenerates projectively under the symplectic group to a highest-weight vector of one of these summands: choose a nonzero highest-weight coordinate after a change of basis and apply a strictly dominant diagonal subgroup. In the coupled slot $\mathcal B_0\oplus\mathcal B_1$, the even and odd highest weights are distinct as well. Rank can only drop under this degeneration. Thus for either tensor in (9), every nonzero $b$ induces a map from its coefficient slot of rank at least

\[
\boxed{\qquad R_s=\operatorname{Cat}_{s+4}.\qquad}
\tag{10}
\]

The tail tensor in fact has minimum rank at least $\operatorname{Cat}_{s+5}$. For the coupled tensor, when $s\ge2$ the stronger bound

\[
\operatorname{rank}(b)\ge4\operatorname{Cat}_{s+4}
\tag{10a}
\]

holds. For an even block with $j<s$, let $t=s-j\ge1$. Instead of adjoining a single isotropic monomial, use the injective primitive product

\[
P^{s+3}(\mathbb C^{2s+6})\otimes
P^t(\mathbb C^{4t})
\hookrightarrow
P^{s+3+t}(\mathbb C^{2s+6+4t}).
\]

The second factor has dimension at least four. At $j=s$, the independent choices of $J$ contribute $\binom{2s}{s-1}\ge4$. The odd blocks have the analogous factor of at least four when $t=s-1-j\ge1$; when $t=0$, their $\binom{2s-1}{s-1}\ge3$ choices multiply $\operatorname{Cat}_{s+5}>3\operatorname{Cat}_{s+4}$. This proves (10a). All primitive blocks used below have nonzero coupling.

## Gram estimate

Set

\[
\begin{aligned}
a&=\dim\mathcal A=\binom{3q-3}q-\binom{3q-3}{q-2},\\
g&=\dim\mathcal G=\binom{3q-3}{q-1}-\binom{3q-3}{q-3},\\
b_0&=\dim\mathcal B_0=\binom{3q-3}{q-3}-1,\\
b_1&=\dim\mathcal B_1=\binom{3q-3}{q-4},\\
b_2&=\dim\mathcal B_2=\binom{3q-3}{q-5},\\
c&=\dim\mathcal T_1=\binom{3q-3}{q+1}-\binom{3q-3}{q-1}.
\end{aligned}
\tag{11}
\]

For the first tensor in (9), rescale the invariant inner product on every irreducible $b$-summand to make the entire $b$-slot Gram operator the identity. This is possible by the nonzero couplings proved above. The target is irreducible, so its Gram operator is $(b_0+b_1)I/c$. The two coefficient slots are irreducible, and their Gram scalars are $b_0/g$ on $\mathcal G$ and $b_1/a$ on $\mathcal A$, by taking traces.

On a rank-$r$ stratum $Y$ of $b$-coefficients, the tangent–kernel projection argument therefore gives

\[
\dim Y\le\theta r,
\qquad
\theta=\max\left(\frac{b_0}{g},\frac{b_1}{a}\right)
+\frac{b_0+b_1}{c}.
\tag{12}
\]

Indeed, the tangent projection has tensor mass $\dim Y$. The rank-$r$ complement of the coefficient kernel removes mass at most $r\max(b_0/g,b_1/a)$, and the rank-$r$ complement of the left kernel removes exactly $r(b_0+b_1)/c$. The tensor vanishes on tangent, kernel, and left kernel, so the sum of the three remaining projection masses is at most twice its total mass. Rearrangement is (12).

For the second tensor in (9), the two other slots are both the irreducible $P_H^q$. The same rescaling gives

\[
\dim Y\le\theta_2r,
\qquad \theta_2=\frac{2b_2}{a}.
\tag{13}
\]

These estimates retain the two appearances of the same $\beta_0$ in (9). For the existence and codimension argument, each injectivity condition is an open condition on that common coefficient; their good opens are intersected, not assigned independent copies.

## Uniform dimension bound

Put $A=\binom{3q-3}q$. Direct adjacent-binomial identities give, throughout $q\ge5$,

\[
\begin{gathered}
a\ge\frac{13}{18}A,\qquad
g>\frac38A,\qquad
c\ge\frac{13}{24}A,\\
b_0<\frac18A,\qquad b_1<\frac1{16}A,
\qquad b_2<\frac1{32}A.
\end{gathered}
\tag{14}
\]

For example,

\[
\frac aA=\frac{3q-2}{2(2q-1)},\qquad
\frac cA=\frac{(3q-2)(q-3)}{2(q^2-1)},
\]

and the latter minus $13/24$ equals $(q-5)(23q-17)/(24(q^2-1))$. The remaining bounds follow from

\[
\begin{aligned}
\frac{\binom{3q-3}{q-1}}A&=\frac q{2(q-1)}>\frac12,\\
\frac{\binom{3q-3}{q-3}}A&=\frac{q-2}{4(2q-1)}<\frac18,\\
\frac{\binom{3q-3}{q-4}}A&=\frac{(q-2)(q-3)}{4(2q-1)(2q+1)}<\frac1{16},\\
\frac{\binom{3q-3}{q-5}}A&=\frac{(q-2)(q-3)(q-4)}{4(2q-1)(2q+1)(2q+2)}<\frac1{32}.
\end{aligned}
\]

For a sharper bound on the coupled tensor, the exact ratios give

\[
\theta<
U(q):=
\frac{(q-2)(q-1)}{(3q-2)(q+1)}
+\frac{(q-2)(q^2-1)}{2(4q^2-1)(q-3)}
<\frac{11}{24}.
\tag{15}
\]

The first summand bounds both $b_0/g$ and $b_1/a$; the second bounds $(b_0+b_1)/c$. To check the last inequality uniformly, subtract $U(q)$ from $11/24$. Its numerator over the positive denominator $24(q-3)(q+1)(2q-1)(2q+1)(3q-2)$ is

\[
284q^4-1201q^3+676q^2+271q-162.
\]

With $z=q-5\ge0$, this becomes

\[
284z^4+4479z^3+25261z^2+58956z+45468>0.
\]

The tail bound from (14) is

\[
\theta_2<\frac9{104}<\frac1{10}.
\tag{15a}
\]

Projectivize the nonzero $b$-slot. A rank-$r$ stratum has dimension at most $\theta r-1$ or $\theta_2r-1$, and a fixed $b$ imposes $r$ linear constraints on its coefficient. Combining with (10), each bad coefficient locus in the slice (7) has codimension strictly greater than $(13/24)R_s+1$. The union of the two bad loci has the same lower codimension bound. Outside that union, (8) forces $b_0=b_x=b_y=b_2=0$ in the quotient.

The bad locus for the full coefficient $\beta\in\Lambda^qW$ is a closed cone, since it is the noninjectivity locus of the actual quotient multiplication matrix. Its intersection with the slice (7) is contained in the union just bounded. The affine dimension theorem for a cone and a linear subspace through the origin implies that the full bad locus has codimension at least the codimension of this intersection inside the slice. Thus (2) holds in the full coefficient space. For $s\ge2$, (10a) improves the coupled bad-locus codimension to more than $(13/6)\operatorname{Cat}_{s+4}+1$. The tail bad locus has codimension greater than $(9/10)\operatorname{Cat}_{s+5}+1>(27/10)\operatorname{Cat}_{s+4}+1$, so it satisfies the same improved bound. Therefore

\[
\boxed{\qquad
\operatorname{codim}\mathrm{Bad}(D)
>\frac{13}{6}\operatorname{Cat}_{s+4}+1
\qquad(s\ge2).
\qquad}
\tag{15b}
\]

We have proved, on the complementary open,

\[
\beta b\in D\Lambda^qW\quad\Longrightarrow\quad b\in\mathbb CD.
\tag{16}
\]

If $Dh=\beta b$, (16) gives $b=tD$, and (3) then gives $h=t\beta$. This proves (1), with no cycle assumption needed on $h$.

## Moving form

The codimension bound (2) is uniform on the rank-$(m-2)$ orbit. The full-rank case has the stronger bound $(19/24)\operatorname{Cat}_{s+5}+1$ from [the symplectic theorem](symplectic-row-injectivity.md). Therefore any fixed family of forms of rank at least $m-2$ and dimension less than $(13/24)\operatorname{Cat}_{s+4}+1$ can be absorbed by the coefficient codimension estimate.

In particular, every family of at most three parameters is absorbed throughout $s\ge1$, since $\operatorname{Cat}_{s+4}\ge\operatorname{Cat}_5=42$ and $(13/24)42+1>3$.

To absorb every form of rank at least $m-2$, it suffices to dominate the entire projective two-form parameter dimension $\binom m2-1$. The ratio $\operatorname{Cat}_{s+4}/\binom{6s+8}{2}$ increases for $s\ge1$: the Catalan growth factor is $(4s+18)/(s+6)\ge22/7$, while the binomial growth factor is at most $190/91<22/7$. For every $s\ge2$, the stronger bound (15b) gives

\[
\frac{13}{6}\frac{\operatorname{Cat}_{s+4}}{\binom{6s+8}{2}}
\ge\frac{13}{6}\frac{132}{190}
=\frac{143}{95}>1.
\tag{17}
\]

The full-rank bound also exceeds $(13/6)\operatorname{Cat}_{s+4}+1$, since $\operatorname{Cat}_{s+5}>3\operatorname{Cat}_{s+4}$ and $19/8>13/6$. Thus every form of rank at least $m-2$ is absorbed, proving the simultaneous assertion for all odd $q\ge7$. These are uniform inequalities on dimension formulas, not finite exterior-instance computations.

## Decomposable perturbation obstruction

A different degeneration behaves fundamentally worse. Suppose a nonzero degree-$(q-3)$ multiplier $D$ is divisible by a decomposable two-form $xy$. Its multiplication kernel on $\Lambda^qW$ contains the full degree-$q$ part $\mathcal I_{x,y}^q=(x,y)\cap\Lambda^qW$ of the ideal generated by $x,y$.

For any $\beta\in\Lambda^qW$, put $K_\beta=\operatorname{Ann}(\beta)^q$ and $A=\binom mq$. Since $\binom m{2q}=\binom m{q-1}=A/2$,

\[
\dim K_\beta\ge\frac A2.
\]

Consequently,

\[
\begin{aligned}
\dim\bigl(K_\beta\cap\mathcal I_{x,y}^q\bigr)
&\ge\frac A2-\binom{m-2}q\\
&=A\frac{q^2+3q-2}{2(3q-1)(3q-2)}
>\frac A{18}>1
\qquad(q\ge5).
\end{aligned}
\tag{18}
\]

The penultimate inequality follows from $9(q^2+3q-2)>(3q-1)(3q-2)$; the last follows, for example, from $A\ge\binom{3q-1}{2}>18$. After quotienting by the at-most-one-dimensional degree-$q$ boundary, a nonzero cohomology kernel remains. Thus any such $D$ fails row injectivity for every coefficient $\beta$.

This rules out a natural common-star perturbation construction. If $\eta_i=xv_i$ are decomposable quadrics with a common factor, then $\eta_i^2=0$, and

\[
(\omega+\eta_i)^s=\omega^s+s\omega^{s-1}\eta_i.
\]

Any linear combination whose $\omega^s$ coefficient cancels is divisible by the decomposable quadric $x\sum_i t_iv_i$. A four-dimensional span of these powers therefore contains nonzero multipliers excluded by (18).

The corank-two theorem handles powers of high-rank degenerate forms. It does not assert that a linear combination of four powers is again such a power. The common-star obstruction shows why the simplest attempt to force that property through square-zero perturbations fails.

The obstruction extends to all perturbations supported on one four-plane. Suppose $\omega_i=\omega+\eta_i$, with $\eta_i\in\Lambda^2S$ and $\dim S=4$, for four coefficient choices. Since $\eta_i^3=0$,

\[
\omega_i^s=\omega^s+s\omega^{s-1}\eta_i
+\binom s2\omega^{s-2}\eta_i^2,
\tag{19}
\]

where the last term is omitted when $s=1$. On the projective coefficient plane $\sum_i t_i=0$, put $Q=\sum_i t_i\eta_i$. The homogeneous quadratic equation $Q^2=0$ has a projective solution over $\mathbb C$. If $Q\ne0$, it is decomposable, say $Q=xy$. Every $\eta_i^2$ is a multiple of $\operatorname{vol}_S$, which is divisible by $xy$. Thus $\sum_i t_i\omega_i^s$ is divisible by $xy$. If $Q=0$, the surviving volume term has a decomposable quadratic factor as well, or the whole multiplier is zero. In either case, (18) or linear dependence supplies a nonzero rank-one row-kernel tuple whenever $H_\beta^q\ne0$.

Therefore four powers obtained from perturbations on a common four-plane cannot have every nonzero coefficient combination act injectively on $H_\beta^q$. This obstruction holds uniformly in odd $q\ge5$ and preserves the same actual four coefficient powers.

There is a further asymptotic obstruction for a single pencil with a low-rank direction. Suppose

\[
D_i=(\omega+t_i\eta)^s,\qquad \operatorname{rank}\eta\le8.
\]

Choose nonzero coefficients $c_i$ annihilating the moments of degrees zero, one, and two. When $s<3$ the resulting multiplier is zero. Otherwise

\[
D=\sum_i c_iD_i
\]

has degree at least six in an eight-plane $S$ containing the support of $\eta$; only the terms involving $\eta^3$ and $\eta^4$ can survive. Thus every degree-$q$ form with $S$-degree at least three annihilates $D$.

The fraction of $\Lambda^qW$ occupied by those forms is

\[
\delta_q=
\frac{\sum_{k=3}^{8}\binom8k\binom{m-8}{q-k}}{\binom mq}
\longrightarrow
\sum_{k=3}^{8}\binom8k\left(\frac13\right)^k
\left(\frac23\right)^{8-k}
=\frac{1163}{2187}>\frac12.
\tag{20}
\]

Since $\dim K_\beta\ge\frac12\binom mq$, the intersection with this annihilator subspace has dimension at least $(\delta_q-\frac12)\binom mq$. For all sufficiently large odd $q$, this exceeds one, uniformly in $\beta$. It therefore leaves a nonzero cohomology kernel after removing the degree-$q$ boundary. If $D=0$, linear dependence already gives the row obstruction. Hence a pencil direction of rank at most eight cannot furnish the required four powers for all sufficiently large odd $q$.
