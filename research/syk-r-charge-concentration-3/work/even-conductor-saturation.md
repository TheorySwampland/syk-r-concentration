# Ideal-power saturation and the even conductor

Date: 2026-10-28. Status: the syzygetic identity, all-power identity, Rees conductor, and body-derived obstruction below have complete arguments; independent review remains pending. No exclusion of the remaining even scalar-remainder kernel is proved.

The unit [entry](../ENTRY.md) was read in full. The completed exact input is [conormal-truncation-conductor.md](conormal-truncation-conductor.md). This branch retains its incoming Cartan quotient and does not replace an image after body substitution by the tensor product of its polynomial image. No finite rank calculation, parameter enumeration, RESULT edit, or commit is used.

## Polynomial ideal structure

Keep $h\ge2$, $q=2h+1$, $S=\mathbb C[x_1,x_2,x_3]$, and the actual relative Pfaffian ideal

$$
I=(P_1,\ldots,P_q),\qquad A=S/I,
\qquad I^2=\mathfrak m^{2h}.
$$

Each $P_i$ has standard degree $h$. The actual product basis and its complete linear relation map are

$$
\operatorname{Sym}^2U\xrightarrow{\sim}S_{2h},
\qquad
Z\longmapsto\Omega Z-Z^{\mathsf T}\Omega.
\tag{1}
$$

**Proposition.** Multiplication gives an isomorphism

$$
\boxed{\operatorname{Sym}^2_S I\xrightarrow{\sim}I^2.}
\tag{2}
$$

**Proof.** The scalar Pfaffian resolution presents $I$ by $S(-h)\otimes U$ with linear relations $\Omega(S(-h-1)\otimes U)$. The symmetric square is therefore presented by $S(-2h)\otimes\operatorname{Sym}^2U$, modulo products of those linear relations with the generators. In matrix notation their image is exactly $\Omega Z-Z^{\mathsf T}\Omega$, up to an invertible constant normalization. The completed linear resolution in (1) says that these are all polynomial relations among the actual products $P_iP_j$. Hence the multiplication quotient is precisely $I^2$. $\square$

Thus I is syzygetic in the ordinary polynomial sense. This is an actual presentation statement, rather than a comparison of Hilbert functions alone.

There is also a uniform description of all its higher powers:

$$
\boxed{I^k=\mathfrak m^{kh}\qquad(k\ge2).}
\tag{3}
$$

Indeed $A$ has socle degree $2h-2$, so $I_j=S_j$ for $j\ge2h-1$. Since I is generated in degree h,

$$
I_hS_{kh}=I_{(k+1)h}=S_{(k+1)h}\qquad(k\ge2).
$$

Starting from the accepted square identity and multiplying by I proves (3).

## What the Rees conductor retains

Put $J=\mathfrak m^h$. Then $IJ=J^2$, since $I_hS_h=I_{2h}=S_{2h}$. In particular $J^2=I^2$. Every $u\in J$ is integral over I: it satisfies $u^2+c_2=0$ with $c_2=-u^2\in I^2$.

Conversely an element integral over I cannot have polynomial order below h. In a monic integral equation, its leading power would then have strictly smaller order than every other term, which is impossible. Hence

$$
\overline I=\mathfrak m^h.
\tag{4}
$$

The Rees inclusion

$$
\mathcal R(I)=\bigoplus_{k\ge0}I^kt^k
\subseteq
\mathcal R(J)=\bigoplus_{k\ge0}J^kt^k
$$

agrees in every Rees degree except one. Its quotient is exactly $(J/I)t$, annihilated by every positive Rees-degree element of $\mathcal R(I)$.

The ordinary ideal conductor is

$$
\boxed{(I:J)=\mathfrak m^{h-1}.}
\tag{5}
$$

To prove the reverse containment, take a nonzero homogeneous class of degree $j\le h-2$ in the Gorenstein algebra A. Its perfect socle pairing has a nonzero partner of degree $2h-2-j\ge h$, represented by an element of J. Thus it does not annihilate J. Every degree at least $h-1$ does annihilate J in A because their product lies above the socle. This proves (5).

Consequently the conductor of the displayed Rees inclusion is

$$
\boxed{
\mathfrak m^{h-1}\ \oplus\
\bigoplus_{k\ge1}I^kt^k.}
\tag{6}
$$

This ordinary Rees conductor is not the body-derived scalar-remainder map $\lambda_g$. All higher powers and (4)–(6) are insensitive to the relative embedding $I_h\subset S_h$, except through the retained degree-one piece I itself. Forgetting that embedding loses information still used by the actual Cartan jet and by $\lambda_g$.

## Exact body base change of syzygeticity

For the remaining even sector, work with the commutative even body algebra

$$
\mathcal E=\Lambda^{\mathrm{even}}Z.
$$

All S maps have even physical degree, so this retains exactly the even components under discussion. Put

$$
V=I\otimes_S\mathcal E,
\qquad K=\operatorname{Tor}_1^S(A,\mathcal E),
\qquad T=S/I^2.
$$

The actual image ideal $I\mathcal E$ fits into

$$
0\longrightarrow K\longrightarrow V
\longrightarrow I\mathcal E\longrightarrow0.
\tag{7}
$$

Similarly,

$$
0\longrightarrow\operatorname{Tor}_1^S(T,\mathcal E)
\longrightarrow I^2\otimes_S\mathcal E
\longrightarrow I^2\mathcal E\longrightarrow0.
\tag{8}
$$

Symmetric square commutes with this algebra base change, so (2) gives $\operatorname{Sym}^2_{\mathcal E}V\cong I^2\otimes_S\mathcal E$. Quotienting V by K shows that the actual body syzygetic defect has the exact presentation

$$
\boxed{
K\otimes_{\mathcal E}V
\longrightarrow\operatorname{Tor}_1^S(T,\mathcal E)
\longrightarrow
\ker\bigl[\operatorname{Sym}^2_{\mathcal E}(I\mathcal E)
\to I^2\mathcal E\bigr]
\longrightarrow0.}
\tag{9}
$$

The first map is the image of the symmetric product of K with V under (2). It lands in the kernel in (8), because K maps to zero in the actual body. Formula (9) therefore retains the incoming quotient rather than identifying V with $I\mathcal E$.

At the critical physical degree $f=6h+4$, the completed truncation theorem gives $\operatorname{Tor}_1(T,\mathcal E)_f=0$. Thus the ordinary body syzygetic defect in (9) already vanishes in that degree. This does not settle the conductor problem: its next derived relation space remains nonzero.

## The retained higher correction is genuinely present

The exact sequence $0\to I^2\to S\to T\to0$ gives

$$
\operatorname{Tor}_1^S(I^2,\mathcal E)_f
\cong\operatorname{Tor}_2^S(T,\mathcal E)_f.
\tag{10}
$$

In every actual even body channel $(a,b)$, write $b=2c$ and $s=h+1-a-2c\ge0$. The completed input identifies its multiplicity space with

$$
\mathcal Q_{a,2c}=
\frac{S_{2h-1-c}\otimes U_2}
{\alpha_B(S_{h-3+a+c}\otimes U_3)}.
\tag{11}
$$

The incoming last Cartan image in (11) is essential. Even after that quotient, the space is nonzero in every allowed even channel.

Here is a uniform polynomial witness. Put $u=2h-1-c\ge0$ and let $J=s+c+1$. Choose a semisimple coefficient $x_0$ with $Q_B(x_0)=1$, a linear form $\ell$ with $\ell(x_0)\ne0$, and a highest spin-J vector v in $U_2$. The actual middle body symbol has eigenvalue

$$
J\prod_{m=1}^{c}(J^2-m^2)\ne0
$$

on v at $x_0$, since $J\ge c+1$. Therefore $\mathscr D_B(\ell^uv)$ is a nonzero polynomial. Exactness over S says $\ker\mathscr D_B=\operatorname{im}\alpha_B$, so $\ell^uv$ gives a nonzero class in (11). This is a symbolic argument for all channels, with no finite parameter substitution or rank calculation.

Thus the linear relation resolution of $I^2$ does not remain exact after the actual even body substitution, despite both the polynomial syzygetic identity (2) and the vanishing ordinary defect in (9). The nonzero group (10), with its incoming quotient retained, is precisely the level at which a simple polynomial factorization can acquire a derived obstruction.

## Saturation cannot remove that obligation

The body algebra is finite-dimensional and every positive-degree S variable acts nilpotently. Hence a sufficiently high power of I annihilates every finite body module used here. For every submodule N of such a module M,

$$
(N:_M I^\infty)=M.
\tag{12}
$$

Indeed $I^kM=0\subseteq N$ for sufficiently large k. Thus ordinary I-saturation, or localization away from its maximal-ideal support, removes all these body classes indiscriminately. It cannot distinguish the desired factorization from a nonzero conductor class.

The remaining $\lambda_g=0$ question must therefore use the actual correlated maps into (11), including the Cartan jet $P^{\mathsf T}L_YP$ and the scalar remainder modulo incoming body relations. Equations (2)–(6) do not by themselves force that class to vanish; equations (7)–(11) identify the derived correction that an ordinary ideal-power argument would otherwise omit. No nonzero even conductor class, and no exclusion of all such classes, is claimed.
