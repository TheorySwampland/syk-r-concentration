# The leading map of the actual pair pencil

Date: 2026-10-28. Status: the universal Lefschetz classification, generic deformed-lowering reduction, and exact kernel sequence below are proved. The remaining correlated primitive restriction is open. Independent review pending.

This note uses the exact affine pencil in [the pair reduction](collision-dunkl-pair.md), with $q\ge2$, $p=q+1$, and $N'=3q$. All remaining weights b stay symbolic. The actual projected powers J and G are never varied independently.

## Actual leading coefficient

Put

$$
J=\pi_{q-1}(W^{q-1}),\qquad G=\pi_q(W^q),\qquad
c=\frac{4q}{(q+2)^3(q+3)}.
$$

The source is $E\oplus P_q$, where $E=P_{q+1}\oplus LP_q\oplus L^2P_{q-1}$. The frozen exact normalization gives

$$
\mathcal A_1(u,\beta)=
\left(cL^2Ju,\
-\frac c2LJ(Lf+2q+2)u,\
\frac c4J[L^2f^2+2(q+1)Lf+2(q+1)(q+2)]u,\
cL^2J\beta+Gu\right).
\tag{1}
$$

Write $u=u_++Lu_0+L^2u_-$, with primitive factors of degrees $q+1,q,q-1$, and put $a=Ju_+$, $b=LJu_0$, $d=L^2Ju_-$ in degree $2q$. Omitting c and the second row's sign, the first three rows are

$$
\boxed{
L^2(a+b+d),\quad
L\left((q+1)a+\frac{3q+2}{2}b+2(q+1)d\right),\quad
\frac{(q+1)(q+2)}2a+(q+1)^2b+(q+1)(2q+3)d.}
\tag{2}
$$

The aligned scalar matrix has determinant $q(q+1)(q+2)/4\ne0$.

## Universal outer kernel

Decompose degree $2q$ by ordinary primitive index j, $0\le j\le q$. For $j\le q-2$, L and $L^2$ are injective into the displayed target strings, so all three product components in (2) vanish separately. At $j=q-1$ the two surviving rows have kernel

$$
\boxed{
(a,b,d)_{q-1}
=\left(2(2q+1)(q+2),-4(q+1)^2,q^2\right)\eta,
\qquad \eta\in L^{q+1}P_{q-1}.}
\tag{3}
$$

At $j=q$, only the last row survives:

$$
\boxed{(q+2)a_q+2(q+1)b_q+2(2q+3)d_q=0.}
\tag{4}
$$

Let $\mathcal K_{\rm out}$ be this fixed outer subspace of $(T_{2q})^3$. The actual even kernel of the first three rows is precisely

$$
W_J=\{u\in E:(Ju_+,LJu_0,L^2Ju_-)\in\mathcal K_{\rm out}\}.
\tag{5}
$$

The three products are actual correlated images, not arbitrary outer coordinates. All primitive types and L strings retain their actual capacity restrictions.

Primitive products of degrees a,b have no primitive component below $|a-b|$. Indeed a degree-a multiplication operator has tensor spin a under the global $\mathfrak{sl}_2$, giving one inequality, and symmetry gives the other. Thus the three products in (2) have minimal primitive indices two, one and zero, respectively. In particular the first three rows impose $\langle J,u_-\rangle=0$. Their primitive-zero target has two forced missing scalar directions; for $q\ge3$, their primitive-one target has a further forced missing copy of $P_1$. Further defects of the actual product maps remain possible.

## Available generic multiplication facts

The pinned [forced-kernel theorem](https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09/problem/0039-syk-r-charge-concentration/attempt/20261027-primitive-detection/work/projected-power-forced-kernel.md), applied to degree $q-1$ on $3q$ sites, gives on a common actual-weight open:

$$
J:T_{q-1}\to T_{2q-2}\text{ and }J:T_q\to T_{2q-1}
\text{ are injective},
$$

$$
J:T_{q+1}\to T_{2q}\text{ is onto},\qquad
M:=LJ:T_q\longrightarrow T_{2q}\text{ is an isomorphism},
$$

$$
L^3J:T_{q-1}\longrightarrow T_{2q+1}\text{ is an isomorphism}.
\tag{6}
$$

The pinned [balanced primitive Frobenius theorem](https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09/problem/0039-syk-r-charge-concentration/attempt/20261027-primitive-detection/work/projected-power-balanced-frobenius.md) additionally gives nondegeneracy of

$$
\mathcal B_1(x,y)=\mathcal F_{3q}(LJxy)\quad(x,y\in P_q),
\qquad
\mathcal B_3(x,y)=\mathcal F_{3q}(L^3Jxy)\quad(x,y\in P_{q-1}).
\tag{7}
$$

These are statements about the same J, and their established opens may be intersected. They do not assert nondegeneracy of arbitrary cross blocks or modified Schur complements.

## Deformed lowering and the complete even condition

Define

$$
\boxed{D_J=M^{-1}J:T_{q+1}\longrightarrow T_q.}
\tag{8}
$$

Then $D_JL=I$. The ordinary decomposition $T_{q+1}=P_{q+1}\oplus LT_q$ gives the exact ambient annihilator graph

$$
\ker(J|T_{q+1})=\{x-LD_Jx:x\in P_{q+1}\}.
\tag{9}
$$

Its intersection with E is still a primitive restriction.

Pulling the third row of (2) back by M gives

$$
\frac{(q+1)(q+2)}2D_Ju_+
+(q+1)^2u_0+(q+1)(2q+3)Lu_-=0.
$$

Thus $D_Ju_+$ must lie in $P_q\oplus LP_{q-1}$. Write it uniquely as $y+Lz$. The third row fixes

$$
\boxed{
u_0=-\frac{q+2}{2(q+1)}y,\qquad
u_-=-\frac{q+2}{2(2q+3)}z.}
\tag{10}
$$

The remaining two rows are exactly

$$
L^2J(\alpha y+\beta Lz)=0,\qquad
L^3J(\gamma y+\delta Lz)=0,
\tag{11}
$$

where

$$
\alpha=\frac{q^2}{4(q+1)},\quad
\beta=\frac{(q+1)^2}{2q+3},\quad
\gamma=\frac q{2(q+1)},\quad
\delta=\frac{3q+4}{2(2q+3)}.
$$

Their determinant is $\alpha\delta-\beta\gamma=-q(q+2)^2/[8(q+1)(2q+3)]\ne0$. Applying L to the first equation and combining with the second gives the equivalent conditions

$$
L^3Jy=0,\qquad L^4Jz=0,\qquad
L^2J(\alpha y+\beta Lz)=0.
\tag{12}
$$

Keep the genuine cross term by defining $T_J:P_q\to P_{q-1}$ through (7):

$$
\boxed{
\mathcal B_3(T_Jy,t)=\mathcal F_{3q}(L^2Jyt)
\quad(t\in P_{q-1}).}
\tag{13}
$$

Pair the last equation of (12) with $P_{q-1}$. It gives $z=-\rho T_Jy$, where $\rho=q^2(2q+3)/[4(q+1)^3]$. Its pairing with $LT_{q-2}$ is already zero by the first two equations. Hence the complete characterization of $W_J$ is

$$
\boxed{
\begin{gathered}
D_Ju_+=(I-\rho LT_J)y,\qquad
L^3Jy=0,\qquad L^4JT_Jy=0,\\
u_0=-\frac{q+2}{2(q+1)}y,\qquad
u_-=\frac{q+2}{2(2q+3)}\rho T_Jy.
\end{gathered}}
\tag{14}
$$

No cross block has been dropped. The unresolved even restriction is the actual primitive preimage of $(I-\rho LT_J)y$ under $D_J|P_{q+1}$ together with the two J constraints.

## Fourth row and exact kernel sequence

Set

$$
B_J=L^2J:P_q\longrightarrow T_{2q+1},
\qquad
\overline G:W_J\longrightarrow T_{2q+1}/B_JP_q,\quad
u\longmapsto[Gu].
$$

The full leading map has the exact sequence

$$
\boxed{
0\longrightarrow\ker B_J
\longrightarrow\ker\mathcal A_1
\longrightarrow\ker\overline G
\longrightarrow0.}
\tag{15}
$$

The first arrow sends $\beta$ to $(0,\beta)$; the second sends $(u,\beta)$ to u. For $u\in\ker\overline G$, the fourth row has a solution $cB_J\beta=-Gu$, and its solutions differ by $\ker B_J$. This retains the odd-from-even term of the actual pair pencil.

Fusion shows that $B_JP_q$ has no primitive-zero target. Therefore

$$
\boxed{\dim\ker B_J\ge\kappa_q+1,\qquad
\kappa_q=\frac1{2q+1}\binom{3q}{q}.}
\tag{16}
$$

The source dimension is $\mu_{3q}(q)$ and the allowed target dimension is at most $\binom{3q}{q-1}-1$; their difference is exactly (16).

The primitive-zero part of Gu comes only from $GLu_0$. Hence every $u\in\ker\overline G$ necessarily satisfies

$$
\boxed{\langle G,u_0\rangle=0,}
\tag{17}
$$

equivalently $\langle G,y\rangle=0$ in (14). Its normalized primitive-zero target term is

$$
\frac{(-1)^q q!}{(3q)!}\langle G,u_0\rangle L^{2q+1}.
$$

The remaining positive-primitive part of the fourth-row quotient must also vanish.

## Remaining recursive gap

The new reduction is for the genuine leading kernel at infinity. Its universal outer matrix is explicit; the ambient and primitive Frobenius opens are available; and the complete even condition is (14), followed by the correlated G quotient (15).

A recursive closure must determine this primitive preimage/intersection and the subsequent $\mathcal A_0$ action on it. No injectivity of $D_J|P_{q+1}$, no rank of $T_J$, and no vanishing of the G quotient is asserted. These are the missing statements, rather than an ambient multiplication rank or an omitted fourth row.

No finite model instance, numerical exterior rank, RESULT edit, or commit was used.
