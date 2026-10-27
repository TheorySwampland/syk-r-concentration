# Weighted source projection and the quartic test

Date: 2026-10-27. Author: Lacia research team. Status: an exact weighted cohomology module description and an exact identification of the quartic annihilation test, awaiting independent review. The unit entry was reread in full and the Markdown style skill was applied. No finite exterior instance, enumeration, or numerical rank calculation was used.

The source projection of weighted cohomology has an especially simple image: it is zero below the secondary source degree, equals the extra secondary kernel in that degree, and equals the entire coefficient quotient in every higher degree. Consequently, generation of the common-annihilator ideal does not imply generation of weighted cohomology by its lowest radical. The quartic test detects only the intersection of the radical shadow with the pure test space. That intersection is the fourth exact correction plus at most one boundary-source direction, and is already annihilated by $K$. Thus the existing quartic identity supplies no further source-product restriction through this projection argument. No mixed divisor or positive enlargement is proved.

## Actual weighted complex

Let $q\ge29$ be odd, $N=3q-3$, $E=\Lambda W$, and

$$
h=q-5,\qquad k=q-4,\qquad m=2q-5.
$$

Use the middle-isomorphism and low-syzygy opens established in [common-annihilator-quadratic-generation.md](common-annihilator-quadratic-generation.md):

$$
H:E^{q+1}\xrightarrow{\sim}E^{2q-4},
\qquad J=(H,\eta),\quad Q=E/J,
\quad\mathcal Z=\operatorname{Ann}_E(H,\eta).
\tag{1}
$$

In particular, a relation $Ha=\eta b$ with $\deg a\le q$ is zero below the top eligible degree, and at $\deg a=q$ is a scalar multiple of $(a,b)=(\eta,H)$. These statements hold on a generic full-pair open and on the corresponding fixed-power coefficient open.

Let $u$ be odd of weight five and set

$$
\widetilde E=E\otimes\Lambda(u),\qquad F=\eta+uH,
\qquad \mathcal H=H_F(\widetilde E).
\tag{2}
$$

A weight-$d$ cycle is a pair

$$
y+ux,\qquad y\in E^d,\ x\in E^{d-5},
\qquad \eta y=0,\quad Hy=\eta x.
\tag{3}
$$

Its boundaries have the form

$$
F(a+ub)=\eta a+u(Ha-\eta b).
\tag{4}
$$

The top weight is $N+5=3q+2$. Exterior Frobenius duality induces a perfect pairing

$$
\mathcal H^d\times\mathcal H^{3q+2-d}\longrightarrow\mathbb C.
\tag{5}
$$

## Source projection and pure boundary

There is a well-defined source projection

$$
\pi_d:\mathcal H^d\longrightarrow Q^{d-5},
\qquad [y+ux]\longmapsto[x].
\tag{6}
$$

For $t\in E^a$, the exterior convention gives $\pi(t\alpha)=(-1)^a t\pi(\alpha)$. In particular its image, with the degree shift understood, is a graded ideal $\mathcal L\subset Q$.

Define the pure-boundary ideal

$$
\mathcal B=\eta\bigl((\eta):H\bigr)
=\{\eta a:Ha\in(\eta)\}\subset\mathcal Z.
\tag{7}
$$

Equation (4) identifies exactly the boundaries that are pure exterior forms. Consequently, in every weight there is an exact sequence

$$
\boxed{
0\longrightarrow\mathcal Z^d/\mathcal B^d
\longrightarrow\mathcal H^d
\xrightarrow{\pi_d}\mathcal L^{d-5}
\longrightarrow0.
}
\tag{8}
$$

For the kernel assertion, if $x=Ha+\eta b$, subtract the boundary $F(a-ub)$ from (3). The result is the pure common-annihilator cycle $y-\eta a$. This retains both parts of the boundary repair.

Pairing a cycle of weight $a+5$ with a pure cycle in $\mathcal Z^{N-a}$ depends only on its source class in $Q^a$. Thus the adjoint of (6) is the pure-cycle inclusion. It follows that

$$
\boxed{
\mathcal L^a=(\mathcal B^{N-a})^\perp\subset Q^a,
}
\tag{9}
$$

where $Q^a$ and $\mathcal Z^{N-a}$ are paired perfectly by ordinary exterior duality.

## The source image is a truncated quotient

The low-syzygy row determines the first pure-boundary degrees exactly:

$$
\boxed{
\mathcal B^d=0\quad(d\le2q),
\qquad
\mathcal B^{2q+1}=\operatorname{im}S_{H,\eta},
\quad S_{H,\eta}=\eta H^{-1}\eta.
}
\tag{10}
$$

Indeed, a pure boundary of degree $d\le2q$ is $\eta a$ with $\deg a=d-q\le q$ and $Ha=\eta b$. The low-syzygy statement forces $a=0$, or at its endpoint $a=\lambda\eta$; either way $\eta a=0$. At degree $2q+1$, every such relation has the unique form $a=H^{-1}(\eta b)$ with $b\in E^k$, giving the second assertion.

Set

$$
K=\ker S_{H,\eta},\qquad R=K/HW,\qquad r=\dim R.
\tag{11}
$$

The complete image of the source projection is

$$
\boxed{
\mathcal L^a=0\ (a<k),\qquad
\mathcal L^k=R\subset Q^k,
\qquad
\mathcal L^a=Q^a\ (a\ge k+1).
}
\tag{12}
$$

For $a\ge k+1=q-3$, one has $N-a\le2q$, so (9)--(10) give the final assertion. At $a=k$, the annihilator of $\operatorname{im}S$ is $K$ under the symmetric secondary pairing, giving $R$ in $Q^k=E^k/HW$.

For $a<k$, a cycle (3) has output degree $d=a+5\le q$. Its first equation is one of the same low syzygies. Below $d=q$ the pair is zero; at $d=q$ it is a scalar multiple of $F$, hence a boundary. This proves the first assertion and also gives

$$
\mathcal H^d=0\quad(d\le q),\qquad
\mathcal H^d=0\quad(d\ge2q+2)
\tag{13}
$$

by weighted duality. In particular, $\mathcal B^d=\mathcal Z^d$ for $d\ge2q+2$.

The interior weighted cohomology dimensions are therefore completely determined by $Q$:

$$
\boxed{
\dim\mathcal H^{q+1}=\dim\mathcal H^{2q+1}=r,
}
$$

$$
\boxed{
\dim\mathcal H^d
=\dim Q^{d-5}+\dim Q^{N-d}
\qquad(q+2\le d\le2q).
}
\tag{14}
$$

For completeness, the quotient Hilbert function on the same open is

$$
\dim Q^a
=\binom Na-\binom N{a-h}-\binom N{a-q}
+\binom N{a-h-q}
\quad(0\le a\le m),
\tag{15}
$$

and it is zero above $m$. Binomial coefficients outside their usual range are zero. This follows from the middle-isomorphism Hilbert function of $E/(H)$ and the injectivity of $\eta$ there through degree $h$. The only secondary corank parameter in (14) occurs at the two endpoint weights.

These are dimension and image statements. No splitting of (8) as an exterior module is asserted.

## The actual pure part of the quartic radical shadow

Let

$$
M=E^4R\subset\mathcal H^{q+5},
\qquad
T=M\cap\mathcal Z^{q+5}.
\tag{16}
$$

The pure inclusion is literal here because $\mathcal B^{q+5}=0$. Represent an element of $M$ by

$$
\sum_i a_i\alpha_{c_i},\qquad
\alpha_c=d_c+uc,\quad d_c=H^{-1}(\eta c),
\quad a_i\in E^4.
$$

It belongs to $T$ exactly when its source sum can be written

$$
\sum_i a_i c_i=Hb+\lambda\eta,
\qquad b\in E^5,\quad\lambda\in\mathbb C.
\tag{17}
$$

Its unique pure representative after the boundary repair is

$$
z=\sum_i a_i d_{c_i}-\eta b.
\tag{18}
$$

The source conormal relation gives

$$
cz=-\lambda\eta d_c=0\qquad(c\in K).
$$

Therefore

$$
\boxed{KT=0,\qquad\Delta_4\subset T,
\qquad\dim(T/\Delta_4)\le1.}
\tag{19}
$$

For the last assertion, the relations in (17) with $\lambda=0$ give exactly $\Delta_4$. The remaining relation parameter has at most one dimension. Its image can be zero; no equality with a one-dimensional quotient is asserted. In particular, if $\eta\notin E^4K$, then $T=\Delta_4$, since $H E^5\subset E^4K$ already.

The possible extra direction in (19) comes from the boundary source $\eta$. It is not an arbitrary source-cohomology class. Equations (17)--(18) are why it still has literal $K$ annihilation.

## What quartic annihilation tests exactly

Put $d=2q-3$ and $a=m-3=2q-8$. The source projection is surjective in this weight:

$$
0\longrightarrow\mathcal Z^d
\longrightarrow\mathcal H^d
\xrightarrow{\pi_d}Q^a\longrightarrow0.
\tag{20}
$$

For a prescribed $x\in Q^a$, there is a lift $\gamma\in\mathcal H^d$ with $\pi_d\gamma=x$ and $E^4\gamma=0$ if and only if

$$
\boxed{\int_W xz=0\qquad\text{for every }z\in T.}
\tag{21}
$$

To prove this, weighted duality identifies $E^4\gamma=0$ with orthogonality of $\gamma$ to $M=E^4R$: the target weight $2q+1$ pairs perfectly with $\mathcal H^{q+1}=R$. Changing a lift by a pure class in $\mathcal Z^d$ changes its functional on $M$. The image of this change consists of exactly those functionals on $M$ that vanish on $T$, because the annihilator of $\mathcal Z^d$ in the complementary weight is the kernel of that weight's source projection, namely $\mathcal Z^{q+5}$. Finite-dimensional duality now gives (21). Pairing with a pure $z$ depends only on the source $x$.

By (19), every actual quadratic source product $x\in K^2$ already satisfies (21). A pure representative, in contrast, requires $[x]=0$ in $Q^a$, equivalently annihilation of the entire $\mathcal Z^{q+5}=E^2\mathcal Z^{q+3}$. The quartic condition tests only $T$, which is already killed by $K$.

On the full-$H$ generic open, the familiar quartic identity has an even shorter explanation. For

$$
\beta(c,c')=c\alpha_{c'},
$$

one has $\alpha_{c'}\alpha_{c''}=0$ literally for every third source. Hence for every $t\in E^4$,

$$
(t\beta(c,c'))\alpha_{c''}=0.
$$

Weighted duality against $R=\mathcal H^{q+1}$ gives

$$
E^4[\beta(c,c')]=0.
\tag{22}
$$

Thus the coefficient-motion proof of (22) supplies an explicit boundary primitive, but the annihilation condition itself already follows from the full graph-product identity. It is not an additional source-product vanishing statement.

## Remaining relation

The exact quadratic test from the common-annihilator generation note remains

$$
Q_0\cong
\frac{\ker[\,K^2\to\operatorname{Hom}(E^2,Q^{2q-6})\,]}
{K^2\cap H E^{q-3}}.
\tag{23}
$$

The present module description does not exhibit a numerator element beyond that forced denominator. It shows precisely why quartic annihilation and ambient ideal generation do not, through the source-projection argument alone, supply that element: their actual intermediate test is (19), already covered by the source conormal identity. This is not a counterexample to mixed-divisor existence. A new actual source-product condition on the full lower space $\mathcal Z^{q+3}$, or a direct relation in (23), is still needed.
