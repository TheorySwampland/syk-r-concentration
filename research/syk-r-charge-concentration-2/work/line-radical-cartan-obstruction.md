# Cartan obstruction for the actual radical lift

Date: 2026-10-23. Author: Lacia research team. Status: exact gauge and derivation identities for the actual transverse lift; no contradiction with the lower gap is proved. The unit entry was reread in full, and the Markdown style skill was applied. No finite exterior instance, numerical rank, or parameter enumeration was used.

This note retains the actual all-vector lift from the [secondary-form note](line-radical-secondary-form.md#lift-using-the-actual-transverse-coefficient). Its symmetrized compatibility tensor defines a nonzero quadratic Koszul class. A gauge that removed this tensor would contradict the lower gap, but the automatic cubic identity does not provide such a gauge.

## Setup

Let $p=q-1$ be even, let $\dim R=n=3p+1$, and write

$$
W=R\oplus\mathbb Ct,
\qquad
\beta=\gamma+t c,
\qquad
\gamma\in\Lambda^{p+1}R,
\quad c\in\Lambda^pR.
$$

Assume that multiplication by $\gamma$ is injective through degree $p-1$, and multiplication by the actual $\beta$ is injective through degree $p$. Put

$$
Z=\operatorname{Ann}(\gamma)^p,
\qquad
0\ne z\in\operatorname{Rad}(Z),
\qquad H_z=0,
\qquad
J=\operatorname{Ann}(\gamma)\cap\operatorname{Ann}(z).
$$

The secondary-form condition supplies a linear map

$$
P:R\longrightarrow\Lambda^pR,
\qquad
\gamma P_x=xc z,
\qquad
zP_x=0.
\tag{1}
$$

Its gauge freedom is exactly

$$
P_x\longmapsto P_x+w_x,
\qquad w\in R^*\otimes Z.
\tag{2}
$$

The relation $zZ=0$ ensures that this change preserves both equations in (1). In particular, $J_p=Z$.

The class $[cz]$ is a nonzero socle class in $H_\gamma^{2p}$. It is a cycle because $\gamma z=0$, and every vector kills it modulo $\gamma$ by (1). If $cz=-\gamma h$ with $h\in\Lambda^{p-1}R$, then

$$
\beta(z-th)=t(cz+\gamma h)=0,
$$

contrary to the degree-$p$ lower gap of $\beta$. This uses the actual transverse coefficient $c$.

## Exact gauge class

Define

$$
S(x,y)=xP_y+yP_x\in\Lambda^{p+1}R.
\tag{3}
$$

The primitive equations and oddness of $\gamma$ give

$$
\gamma S(x,y)=0,
\qquad zS(x,y)=0,
\tag{4}
$$

so $S$ takes values in $J_{p+1}$. It obeys the cubic identity

$$
xS(y,u)+yS(u,x)+uS(x,y)=0.
\tag{5}
$$

Every term in (5) cancels with the term having its first two exterior factors interchanged.

To express the gauge precisely, choose a basis $e_i$ of $R$, let $u_i$ be the corresponding polynomial coordinates, and put

$$
X=\sum_i u_i e_i,
\qquad
P(X)=\sum_i u_i P_{e_i},
\qquad
\delta=X\wedge-.
$$

Here $\delta$ acts on $\operatorname{Sym}(R^*)\otimes\Lambda R$ and satisfies $\delta^2=0$. The quadratic polynomial

$$
\mathcal S(X)=\delta P(X)=X P(X)
$$

has polarization (3). It defines the gauge-invariant class

$$
\boxed{\qquad
\mathfrak s_{z,c}=[\mathcal S]\in
\frac{
\ker\!\left[
\operatorname{Sym}^2R^*\otimes J_{p+1}
\xrightarrow{\ \delta\ }
\operatorname{Sym}^3R^*\otimes J_{p+2}
\right]}
{\delta(R^*\otimes Z)}.
\qquad}
\tag{6}
$$

Its vanishing has the exact meaning

$$
\boxed{\qquad
\mathfrak s_{z,c}=0
\quad\Longleftrightarrow\quad
cz\in\gamma\Lambda^{p-1}R.
\qquad}
\tag{7}
$$

Indeed, if the class is zero, choose a gauge $w$ such that $Q_x=P_x-w_x$ satisfies $xQ_y+yQ_x=0$. Contract this identity against the basis and sum. With

$$
d_Q=\sum_i\iota_i Q_{e_i}\in\Lambda^{p-1}R,
$$

the result is

$$
(n-p+1)Q_x=x d_Q.
$$

Thus $Q_x=xh$ for the fixed form $h=d_Q/(n-p+1)$. Substitution into (1) gives

$$
x(cz+\gamma h)=0\qquad(x\in R).
$$

The form in parentheses has degree $2p<n$, so it is zero. Conversely, if $cz=-\gamma h$, then $P_x-xh\in Z$, which supplies a gauge with $Q_x=xh$ and $\delta Q=0$.

The same argument also gives

$$
zh=0
\tag{8}
$$

for any primitive obtained in (7): $zQ_x=0$ implies $xzh=0$ for every $x$, and $\deg(zh)=2p-1<n$. The primitive $h$, when it exists, is unique by the lower gap of $\gamma$ in degree $p-1$.

Consequently the actual transverse lift satisfies

$$
\boxed{\mathfrak s_{z,c}\ne0.}
\tag{9}
$$

The cubic identity (5) says that the displayed representative is closed. It does not say that it lies in the gauge image in (6).

## Survival in ordinary cohomology

The obstruction remains nonzero after passing from the common annihilator $J$ to ordinary $\gamma$-cohomology. More precisely, its image is nonzero in

$$
\frac{
\ker\!\left[
\operatorname{Sym}^2R^*\otimes H_\gamma^{p+1}
\xrightarrow{\ \delta\ }
\operatorname{Sym}^3R^*\otimes H_\gamma^{p+2}
\right]}
{\delta(R^*\otimes H_\gamma^p)}.
\tag{10}
$$

Here $H_\gamma^p=Z$. If the image were zero, some gauge $w\in R^*\otimes Z$ would give

$$
\delta(P-w)=\gamma f,
\qquad f\in\operatorname{Sym}^2R^*.
\tag{11}
$$

There is only a scalar exterior primitive in (11), because the exterior degree is $p+1=\deg\gamma$. Applying $\delta$ gives $\gamma Xf=0$. The degree-one injection of $\gamma$, applied coefficientwise in the polynomial variables, implies $Xf=0$, and therefore $f=0$. Equation (11) would then give a zero class in (6), contradicting (9).

This is the first quadratic Koszul obstruction attached to the nonboundary socle class $[cz]$. The condition $H_z=0$ additionally places its literal representative in $\operatorname{Ann}(z)$, as in (4). Its exterior degree is $p+1=q$, where annihilators are allowed; it does not produce an annihilator in the forbidden range through degree $p$ on $W$.

## Derivation identity

Because $p$ is even, the linear map $x\mapsto P_x$ extends uniquely to an odd graded derivation $T$ of $\Lambda R$ of degree $p-1$. In basis notation,

$$
T=\sum_i P_{e_i}\,\iota_i,
\qquad
d=\operatorname{div}T:=\sum_i\iota_iP_{e_i}\in\Lambda^{p-1}R.
\tag{12}
$$

For every homogeneous $a\in\Lambda^rR$, the primitive equations imply

$$
\boxed{\qquad
\gamma T(a)=r\,a c z,
\qquad zT(a)=0.
\qquad}
\tag{13}
$$

For the first identity, substitute $\gamma P_{e_i}=e_i c z$ and use $\sum_i e_i\iota_i a=r a$; the degree-$2p$ form $cz$ commutes with every exterior factor. The second follows from $zP_{e_i}=0$.

Contracting $\gamma P_{e_i}=e_i c z$ and summing gives

$$
\boxed{\qquad
T\gamma-\gamma d=(n-2p)cz=(p+1)cz.
\qquad}
\tag{14}
$$

Contracting $zP_{e_i}=0$ and summing similarly gives

$$
\boxed{Tz=-zd.}
\tag{15}
$$

Thus

$$
[cz]=\frac1{p+1}[T\gamma]
\quad\text{in }\Lambda^{2p}R/(\gamma\Lambda^{p-1}R).
\tag{16}
$$

Equation (16) is a precise principal-Jacobian identity: $T\gamma$ is a sum of the coefficient contractions $\iota_i\gamma$ multiplied by the actual primitives $P_{e_i}\in\operatorname{Ann}(z)^p$. It is not a statement that this derivation is a contraction or that the class vanishes.

Under a gauge change, $T$ changes by the derivation $U$ determined by $U(x)=w_x\in Z$. Contracting $\gamma w_x=0$ shows

$$
U\gamma=\gamma\operatorname{div}U,
$$

so (16) is independent of that gauge modulo the actual principal boundary.

There is also a higher identity. Since $T$ is odd, $T^2$ is an even derivation, and (13) directly implies

$$
\gamma T^2(a)=0,
\qquad zT^2(a)=0,
\qquad
T(P_x)=T^2(x)\in J_{2p-1}.
\tag{17}
$$

For the first equality, apply (13) to the homogeneous form $T(a)$ and use $zT(a)=0$. These higher common annihilators have degree $2p-1$, beyond the available lower-gap range. They do not remove the quadratic obstruction in (6).

## Extension by the full line fiber

The actual lifted space can be enlarged by the whole original line kernel, not only by $tz$. Every $w\in Z$ gives a cycle $tw$, and

$$
(tw)a_x=tx(wz)=0,
\qquad (tw)(tu)=0
\qquad(w,u\in Z, x\in R).
$$

Together with the pairwise zero products of the $a_x$ and their annihilation by $\beta$, this gives an actual zero-product subspace

$$
\boxed{\qquad
\mathcal P=\mathbb C\beta\oplus tZ\oplus\langle a_x:x\in R\rangle,
\qquad
\dim\mathcal P=1+\dim Z+n-\dim\operatorname{Ann}(z)^1.
\qquad}
\tag{18}
$$

The directness is literal. Projection modulo $t$ identifies the image of the last summand with $Rz$; if $xz=0$, the primitive chosen by a fixed linear right inverse is zero, so $a_x=0$. Moreover $\gamma\notin Rz$, since $\gamma=xz$ would give a linear factor and violate its degree-one injection. Thus neither the last summand nor $\mathbb C\beta$ meets the preceding summands.

On the established generic line open, $\dim\operatorname{supp}(z)\ge2q$ implies $\dim\operatorname{Ann}(z)^1\le q-3$. Equation (18) therefore gives

$$
\dim\mathcal P\ge\dim Z+2q+2\ge2q+3.
$$

This retains the entire original line fiber and the same transverse coefficient. It is not a bound on an arbitrary zero-product family.

## Exact affine integration

The condition $H_z=0$ also integrates exactly in the coefficient directions $Rz$. It gives a family of pairwise annihilating endomorphisms, from which constant endpoint kernel follows for every finite parameter.

Put $E=\Lambda^pR$, $A=\Lambda^{p+1}R$, and $V=E/Z$. The symmetric form induced by $B_\gamma$ on $V$ is nondegenerate; denote it by $B$. Multiplication by $z$ descends to

$$
N:V\longrightarrow A^*,
\qquad H_z=NB^{-1}N^{\mathsf T}=0.
$$

For $x\in R$, multiplication by the actual coefficient $xz$ defines a symmetric map $B_{xz}:V\to V^*$, since $xz$ annihilates $Z$. Set

$$
L_x=B^{-1}B_{xz}\in\operatorname{End}(V).
$$

Choose any linear section $s:V\to E$ and write $C_x(u)=x\,s(u)\in A$. The exterior top pairing gives

$$
B_{xz}=C_x^{\mathsf T}N=N^{\mathsf T}C_x.
$$

Although $C_x$ uses the chosen section, $B_{xz}$ and $L_x$ do not. Consequently

$$
\boxed{\qquad
L_xL_y
=B^{-1}C_x^{\mathsf T}
\bigl(NB^{-1}N^{\mathsf T}\bigr)C_y
=0
\qquad(x,y\in R).
\qquad}
\tag{19}
$$

For every $x$, the coefficient $\gamma_x=\gamma+xz$ still kills $Z$. Its induced form on $V$ is $B(I+L_x)$, and $(I+L_x)^{-1}=I-L_x$ by (19). Hence

$$
\boxed{\qquad
\operatorname{Ann}(\gamma+xz)^p=Z
\quad\text{for every }x\in R.
\qquad}
\tag{20}
$$

In fact all annihilator spaces in degrees at most $p$ remain unchanged. For $j\le p$, a form $u\in\Lambda^jR$ is annihilated by a coefficient $\theta\in\Lambda^{p+1}R$ if and only if every degree-$(p-j)$ exterior multiple of $u$ lies in $\operatorname{Ann}(\theta)^p$. The reverse implication follows because a nonzero form $\theta u$ has a nonzero exterior multiple of degree $p-j$, as $(p+1+j)+(p-j)=2p+1\le n$. Apply this characterization to (20). In particular, the full affine family keeps the given lower gap through degree $p-1$.

The primitive map is also unchanged. Choose $P_z(\eta)$ once for the original coefficient. Since $zP_z(\eta)=0$,

$$
\boxed{\qquad
(\gamma+xz)P_z(\eta)=\eta z,
\qquad zP_z(\eta)=0
\quad(x\in R,\ \eta\in A).
\qquad}
\tag{21}
$$

Thus the same nonzero radical vector and its vanishing secondary form persist on the entire affine leaf $\gamma+Rz$. The leaf has dimension $n-\dim\operatorname{Ann}(z)^1$.

This also agrees with the actual transverse lifts. Adding $a_x$ to $\beta$ gives

$$
\beta+a_x=(\gamma+xz)+t(c+P_x),
\qquad (c+P_x)z=cz.
\tag{22}
$$

The old $P_y$ continues to solve $(\gamma+xz)P_y=y(c+P_x)z$, and the same $a_y$ and $tZ$ remain cycles. The lower-gap condition for the full coefficient $\beta+a_x$ holds on the nonempty open of this affine family containing $x=0$; no assertion that it holds for every $x$ is needed here.

Equation (19) is obtained from the actual multiplication maps and the actual primitive condition. It does not replace them by an arbitrary pencil of symmetric matrices. The affine integration supplies additional geometry of the surviving locus, but its dimension alone gives no codimension bound exceeding the moving-line cost.

## Remaining issue

The exact stopping point is a nonzero closed gauge class in degree $q$, with the common-annihilator and derivation identities above, the full zero-product extension (18), and the exactly integrated affine leaf (20)--(21). No argument here makes the class exact, forces $cz$ to be a boundary, or excludes these data on all line quotients of a generic full coefficient.
