# Hodge linear symbol and Gaussian Gram table

Date: 2026-10-27. Author: Lacia research team.

Status: an exact polarized Gaussian identity, its complete signed Hodge-symbol table on the relevant weights, an actual multiplication trace identity, and an actual coefficient witness showing that the pulled-back Gaussian form remains indefinite even on the multiplication-injection open. These explain precisely why this Gaussian test alone does not upgrade raw infinity compatibility to strong compatibility. No raw-kernel vanishing or reduction to the vector-Koszul family is asserted.

The [unit entry](../ENTRY.md) was reread in full. The Markdown style skill was applied. No finite exterior instance, enumeration, or numerical rank calculation is used. This records the symbol calculation for the full primitive Hodge-zero even family from the [forced injection theorem](20261027-hodge-coefficient-forced-injection.md), without replacing the actual multiplication image by a unitary-invariant space.

## Actual raw equation

Let

$$
q=2s+3\ge5,\qquad n=3s+3,\qquad
\dim W=2n,\qquad k=2s+4,\qquad D=L^s.
$$

Choose a compatible real Darboux basis $e_i,f_i$, the Euclidean metric making it orthonormal, and

$$
Je_i=f_i,\qquad Jf_i=-e_i,\qquad
L=\sum_i e_if_i.
$$

Use a Hermitian inner product linear in the first argument. For real $v$, write $c(v)$ for exterior multiplication and $a(v)=c(v)^*$ for Euclidean contraction. Symplectic contraction and the rank-one Lie action are

$$
\iota_v=a(Jv),\qquad \rho_v=c(v)a(Jv).
$$

Let $\alpha\in P_L^{2s+2}W$ be compact-real and of rotation weight zero. Put

$$
B=\Lambda^{2s}W/\mathbb CD,\qquad
\mathcal P=P_L^kW,\qquad S=C_\alpha(B)\subset\mathcal P.
$$

For a linear source $u_1(v)$ retain the actual image

$$
P(v)=C_\alpha(u_1(v)).
$$

The raw infinity condition is

$$
\boxed{\alpha\rho_vP(v)=0\qquad(v\in W).}
\tag{1}
$$

By the primitive transpose pairing and compact reality, (1) is equivalent to Hermitian orthogonality of $\rho_vP(v)$ to $S$. The image $S$ is stable under $J$ because $\alpha$ has weight zero. It is generally not stable under the whole unitary group.

## Polarized Gaussian identity

For any linear family $P:W\to\mathcal P$, with coefficients $P_a=P(E_a)$ in the real orthonormal basis $\{E_a\}$, define

$$
\begin{aligned}
\varepsilon_0P&=\sum_a c(E_a)P_a,&
\varepsilon_JP&=\sum_a c(JE_a)P_a,\\
D_0P&=\sum_a a(E_a)P_a,&
D_JP&=\sum_a a(JE_a)P_a.
\end{aligned}
$$

Also write $(PJ)(v)=P(Jv)$ and $J_{\rm out}P(v)=\rho(J)P(v)$. Norms on linear families are Hilbert--Schmidt norms. For a standard real Gaussian $v$, put

$$
I(P,R)=\mathbb E_v\langle\rho_vP(v),R(v)\rangle.
$$

**Identity.** For arbitrary linear families $P,R$,

$$
\boxed{
I(P,R)=
-\langle J_{\rm out}P,R\rangle
+\langle PJ,R\rangle
+\langle D_JP,D_0R\rangle
-\langle\varepsilon_0P,\varepsilon_JR\rangle.
}
\tag{2}
$$

To verify the signs, expand the four Gaussian coordinates and use their three Wick pairings. Pairing the two coordinates in $\rho_v$ gives

$$
\sum_a c(E_a)a(JE_a)=-\rho(J),
$$

which produces the first term. The cross pairing that contracts the parameter slot of $P$ with the annihilation slot gives the third term. In the other cross pairing, use

$$
c(E_a)a(JE_b)
=\langle JE_b,E_a\rangle-a(JE_b)c(E_a).
$$

Its two terms give the second and fourth terms in (2), respectively.

If $P$ satisfies the actual raw equation (1), then

$$
I(P,R)=0
\quad\text{for every linear }R\text{ with values in }S.
\tag{3}
$$

This is an exact necessary consequence of the raw equation. It is not an equivalent Gaussian test: linear test families do not detect the degree-three Hermite component of a general cubic residual.

In particular, $PJ$ has values in the same actual $S$, and

$$
D_0(PJ)=-D_JP,\qquad
\varepsilon_J(PJ)=\varepsilon_0P.
\tag{4}
$$

## Fixed total weight

Write $W=X\oplus Y$ for the $+i$ and $-i$ eigenspaces of $J$. A family of total symbol weight $t$ satisfies

$$
J_{\rm out}P-PJ=itP.
$$

For the actual source $W^*\otimes B$, the possible $t$ are odd and $|t|\le2s+1$. The raw kernel splits into these weights because $S$ and the equation are rotation invariant. Let $P_X,P_Y$ be the restrictions of $P$ to $X,Y$. Substituting $R=PJ$ in (2) gives the real quadratic form

$$
\boxed{
Q_t(P):=I(P,PJ)
=-t\bigl(\|P_X\|^2-\|P_Y\|^2\bigr)
-\|\varepsilon_0P\|^2-\|D_JP\|^2.
}
\tag{5}
$$

Every actual raw solution of pure total weight obeys $Q_t(P)=0$.

Set

$$
a=\frac{k+t+1}{2},\qquad
b=\frac{k-t-1}{2},\qquad a+b=k,
\qquad c=s+1,
$$

and use $P^{r,d}=\ker\Lambda\cap(\Lambda^rX\otimes\Lambda^dY)$. The ambient weight-$t$ symbol space is

$$
\mathcal V_t=
X^*\otimes P^{a,b}
\oplus X\otimes P^{a-1,b+1}.
\tag{6}
$$

The mixed column Pieri rule decomposes (6) into two copies each of

$$
H_+=P^{a,b+1},\qquad H_-=P^{a-1,b},
$$

and two further irreducible hooks. Denote by $\mathcal H_X$ the hook contained only in the first slot of (6), and by $\mathcal H_Y$ the hook contained only in the second slot. Their highest weights are

$$
\begin{aligned}
\mathcal H_X &: (1^a,0^{n-k},(-1)^{b-1},-2),\\
\mathcal H_Y &: (2,1^{a-2},0^{n-k},(-1)^{b+1}).
\end{aligned}
\tag{7}
$$

For the actual weight range, $a\ge2$ and $b\ge1$, so both hooks exist. At $s=1$, $k=n$ and $H_+=0$; both copies of that higher primitive module are omitted.

The [strong primitive symbol theorem](20261025-fixed-column-linear-primitive-symbol.md#primitive-symbol) says that the strong kernel consists of one diagonal copy of each adjacent primitive module:

$$
P(v)=\iota_vh+\pi_k(vg),\qquad
h\in H_+,\quad g\in H_-,\qquad
\pi_k(vg)=vg-\frac L{s+1}\iota_vg.
\tag{8}
$$

The other copy of each module, together with $\mathcal H_X$ and $\mathcal H_Y$, is the restriction of the symplectic hook $V_{\omega_1+\omega_k}$.

## Adjacent primitive graph

All graph norms below use the exterior Hermitian metric. One may take orthonormal complex Darboux vectors

$$
x_i=\frac{e_i-if_i}{\sqrt2},\qquad
y_i=-i\frac{e_i+if_i}{\sqrt2},\qquad x_iy_i=e_if_i.
$$

In these coordinates, $\iota_{x_i}=\partial_{y_i}$ and $\iota_{y_i}=-\partial_{x_i}$. The convenient trace normalization is

$$
\widehat\varepsilon_0=-i\varepsilon_0,
\qquad \widehat D_J=-iD_J.
$$

The common unit phases do not affect (5).

For $h\in H_+$, write

$$
H_X(h)(x)=\iota_xh,\qquad H_Y(h)(y)=\iota_yh.
$$

Their squared norms are $(b+1)\|h\|^2$ and $a\|h\|^2$. The strong and orthogonal hook graphs are

$$
\bigl(H_X(h),H_Y(h)\bigr),
\qquad
\bigl(aH_X(h),-(b+1)H_Y(h)\bigr).
\tag{9}
$$

On the strong graph,

$$
\widehat\varepsilon_0=-th,\qquad \widehat D_J=0,
\qquad Q_t=0.
$$

On the hook graph, $\widehat\varepsilon_0=2a(b+1)h$ and $\widehat D_J=0$. Therefore

$$
\begin{aligned}
\|P\|^2&=a(b+1)(k+1)\|h\|^2,\\
Q_t(P)&=-a(b+1)(k+1)^2\|h\|^2
=-(k+1)\|P\|^2.
\end{aligned}
\tag{10}
$$

Here $t^2+4a(b+1)=(k+1)^2$. The polarized $Q_t$ pairing between the two graphs in (9) is zero.

For $g\in H_-$, write $G_X(g)(x)=\pi_k(xg)$ and $G_Y(g)(y)=\pi_k(yg)$. Put

$$
A=\frac{s(b+s+1)}{s+1},\qquad
B=\frac{s(a+s)}{s+1},\qquad T=4s+5.
\tag{11}
$$

Then

$$
\|G_X(g)\|^2=A\|g\|^2,\qquad
\|G_Y(g)\|^2=B\|g\|^2,
$$

$$
B-A=\frac{st}{s+1},\qquad
A+B=\frac{sT}{s+1}.
$$

For example, the first norm follows from orthogonal primitive projection:

$$
\sum_i\|\pi_k(x_ig)\|^2
=\left(n-a+1-\frac b{s+1}\right)\|g\|^2=A\|g\|^2.
$$

The strong and orthogonal hook graphs are now

$$
\bigl(G_X(g),G_Y(g)\bigr),
\qquad
\bigl(BG_X(g),-AG_Y(g)\bigr).
\tag{12}
$$

On the strong graph,

$$
\widehat\varepsilon_0=\frac t{s+1}Lg,
\qquad \widehat D_J=\frac{st}{s+1}g,
\qquad Q_t=0.
$$

On the hook graph,

$$
\widehat\varepsilon_0=-\frac{2AB}{s}Lg,
\qquad \widehat D_J=-2ABg,
\qquad \|Lg\|^2=s\|g\|^2.
$$

Consequently

$$
\begin{aligned}
\|P\|^2&=AB\frac{sT}{s+1}\|g\|^2,\\
Q_t(P)&=-AB\frac{sT^2}{s+1}\|g\|^2
=-T\|P\|^2.
\end{aligned}
\tag{13}
$$

The simplifying identity is

$$
t^2+4(b+s+1)(a+s)=(4s+5)^2.
$$

The polarized $Q_t$ pairing between the two graphs in (12) is also zero. Directly, its weighted slot-norm contribution is $-2tAB$, whereas the sum of the two trace contributions is $+2tAB$.

## Complete signed table

The two pure-slot hooks in (7) have both traces zero. This follows either directly or from the fact that the exterior trace targets contain only column primitive representations, whereas these two highest weights are hooks. Since $Q_t$ is unitary invariant, inequivalent summands are orthogonal for its polarization. Equations (9)--(13) therefore give its complete spectrum on (6):

| Symbol summand | Scalar $Q_t(P)/\|P\|^2$ |
| --- | ---: |
| Strong higher primitive graph | $0$ |
| Strong lower primitive graph | $0$ |
| Orthogonal higher primitive graph in the symplectic hook | $-(2s+5)$ |
| Orthogonal lower primitive graph in the symplectic hook | $-(4s+5)$ |
| Pure first-slot hook $\mathcal H_X$ | $-t$ |
| Pure second-slot hook $\mathcal H_Y$ | $+t$ |

The higher rows are omitted when $s=1$. Since $t$ is odd, it is nonzero, and precisely one of the two pure-slot hook signs is positive. Thus the test is genuinely indefinite on the nonstrong symbol.

For example, if $t>0$, a necessary consequence of $Q_t(P)=0$ is the exact balance

$$
t\|P_{\mathcal H_Y}\|^2
=t\|P_{\mathcal H_X}\|^2
+(2s+5)\|P_{H_+,\mathrm{hook}}\|^2
+(4s+5)\|P_{H_-,\mathrm{hook}}\|^2.
\tag{14}
$$

For $t<0$, interchange the two pure-slot hooks and replace $t$ by $|t|$. Equation (14) is a necessary identity, not an existence assertion for an actual raw solution. In particular, the ambient decomposition does not permit projecting an $S$-valued family onto these summands while retaining its values in the same actual $S$.

## Actual multiplication trace

The following identity retains the coefficient multiplication and is independent of the Gaussian test. Choose a representative of $u_1(v)$ and write the actual Lefschetz decomposition

$$
\alpha u_1(v)=Dc(v)+L^{s-1}P(v).
\tag{15}
$$

The symplectic trace $\varepsilon_J$ and ordinary divergence $D_0$ obey

$$
\Lambda\varepsilon_JP=-D_0P,
\qquad \Lambda D_0P=0.
$$

Since $n-k+1=s$, the constant form

$$
H=\varepsilon_JP+\frac LsD_0P
$$

is primitive of degree $k+1$. It is zero at $s=1$, when that primitive degree is above the middle. In every case $L^{s-1}H=0$. Applying $\varepsilon_J$ to (15), using that $\alpha$ and $L$ have even degree and no parameter dependence, gives

$$
\boxed{
M\bigl(\alpha\,\varepsilon_Ju_1\bigr)
=\varepsilon_Jc-\frac1sD_0P,
\qquad
M=(D:\Lambda^{2s+3}W\xrightarrow{\sim}\Lambda^{4s+3}W)^{-1}.
}
\tag{16}
$$

All entries in (16) come from the same actual decomposition (15). A change of the representative of $u_1$ changes both sides compatibly.

For reference, the ambient strong-symbol projection of an arbitrary primitive linear family is

$$
\boxed{
P_{\rm str}(v)
=\frac1{2s+5}\iota_vH
+\frac{s+1}{s(4s+5)}\pi_k(vD_0P).
}
\tag{17}
$$

Indeed, $\varepsilon_J(\iota_vh)=(2s+5)h$, $D_0(\iota_vh)=0$, and

$$
D_0\bigl(\pi_k(vg)\bigr)=\frac{s(4s+5)}{s+1}g.
$$

The residual $P-P_{\rm str}$ has both $\varepsilon_J$ and $D_0$ equal to zero and is the symplectic hook component. Formula (17) is an ambient projection only: it need not preserve $W^*\otimes S$. Subtracting this projection from an actual raw solution is therefore not a justified reduction of the actual multiplication problem. Subtracting an actual vector-Koszul source remains legitimate, but is a different operation.

## Actual indefinite pullback

The positive hook direction is not merely an artifact of enlarging the actual image to the ambient primitive space. For every $s\ge2$, one actual compact-real primitive Hodge-zero coefficient gives both signs of the pulled-back Gaussian form.

Choose disjoint index sets $A_0,B_0,C_0$ of cardinalities $s+1,s+1,s-1$, respectively, and let $R_0$ be the two remaining indices. Let $K$ denote ordinary conjugation in the real Darboux basis. Set

$$
\eta=x_{A_0}y_{B_0},\qquad
\alpha=\eta+K\eta,\qquad
u_0=x_{B_0\cup C_0}.
\tag{18}
$$

The two coefficient monomials are primitive and have weight zero. Thus $K\alpha=\alpha$ and also $\sigma\alpha=\alpha$ for compact conjugation. The conjugate monomial has an $x_i$ factor at every index in $B_0$, so $(K\eta)u_0=0$. Up to an inessential nonzero orientation scalar,

$$
\alpha u_0=x_{A_0\cup C_0}z_{B_0},\qquad
p_0=C_\alpha(u_0)=x_{A_0\cup C_0}h,
\qquad
h\in\mathcal P_2(T_{B_0\cup R_0}).
\tag{19}
$$

Here $h\ne0$. To verify this without an instance calculation, the neutral variable count is $m=s+3\ge5$. If $z_{B_0}$ belonged to $L^s(T_{B_0\cup R_0})_1$, its coefficient on the monomial complementary to a pair $\{r,t\}$ would have the form

$$
q_{rt}=s!\bigl(c_{\rm total}-c_r-c_t\bigr).
$$

For four distinct indices these coefficients obey $q_{rt}+q_{uv}=q_{ru}+q_{tv}$. Taking $\{r,t\}=R_0$ and $u,v\notin R_0$ contradicts the single nonzero complementary-pair coefficient of $z_{B_0}$. Thus its class modulo $L^s(T_{B_0\cup R_0})_1$ is nonzero, which proves (19).

Choose $i\in C_0$, which is possible because $s\ge2$, and define a linear source that is zero on all basis vectors except $y_i$, where its value is $u_0$. Its actual primitive image $P_y$ is zero except for $P_y(y_i)=p_0$. Since $p_0$ has the factor $x_i$ and no factor $y_i$,

$$
\varepsilon_0P_y=D_JP_y=0.
$$

Its total weight is $t=2s+1$, and (5) gives

$$
\boxed{Q_{2s+1}(P_y)=(2s+1)\|p_0\|^2>0.}
\tag{20}
$$

For the same coefficient $\alpha$ and the same $u_0$, use instead the linear source supported at $x_i$. Its actual image $P_x$ has total weight $2s-1$ and only an $X$-input component. Therefore

$$
\boxed{
Q_{2s-1}(P_x)
=-(2s-1)\|p_0\|^2
-\|\varepsilon_0P_x\|^2-\|D_JP_x\|^2<0.
}
\tag{21}
$$

Both directions use the same actual multiplication map. They are not raw solutions: their nonzero Gaussian values rule that out.

The two strict signs persist under sufficiently small real perturbations of $\alpha$ inside $P^{s+1,s+1}$. The [Hodge coefficient theorem](20261027-hodge-coefficient-forced-injection.md#full-zero-image-injection) supplies a nonempty real rank-open subset of this same coefficient space on which $C_\alpha$ is injective. That open is dense in its real form, so it meets the neighborhood preserving both signs. Consequently the actual Gaussian pullback is indefinite even at coefficients with full reduced multiplication injection and zero constant infinity radical. This is an obstruction to a universal sign argument, not an actual weak-symbol counterexample.

## Remaining implication

The complete Gaussian spectrum and the actual witness (18)--(21) establish the limit of an argument using only this necessary quadratic identity. Rotation invariance, compact reality, and known multiplication injection allow the actual raw equation to be tested by (2)--(5); they do not supply a sign that kills all nonstrong components. The exact multiplication relation (16), further polarized raw coefficients, or the remaining same-coefficient full-pencil equations must provide additional information.

No claim is made that constant compressed-radical vanishing suffices to close this gap, that the ambient hook decomposition preserves the actual image, or that the raw equation already has the stronger form $\rho_vP(v)=0$.
