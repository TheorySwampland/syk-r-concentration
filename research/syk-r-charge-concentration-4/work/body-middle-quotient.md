# The middle quotient has an exact two-variable resolution

Date: 2026-11-01. Status: the actual quotient and annihilator resolutions below have complete derivations; independent review is pending. They describe the entire middle primitive module under the two remaining body multipliers, uniformly in every positive even body label. They do not establish compound injection or RC.

The [entry](../ENTRY.md) was reread in full. The accepted [full body presentation](../../syk-r-charge-concentration-3/work/spin-body-decomposition.md) and [minimal body resolution](../../syk-r-charge-concentration-3/work/spin-body-tor.md) supply the actual module and its Hilbert function. No finite physical-parameter enumeration or numerical rank certificate is used.

## Actual module and middle degree

Let $M=M_{s,2c}$ be the full actual body module, where $s\ge0$ and $c\ge1$. Write

$$
S=\mathbb C[x,y,z],\qquad
T=\mathbb C[x,z],\qquad
m=s+c,\qquad p=s+1,\qquad a=2s+2c+3.
\tag{1}
$$

The bottom degree of $M$ is zero and its top degree is $2m$. All variables have relative body degree one. The actual Cartan presentation is

$$
S(-s-1)^a\longrightarrow S^{2c+1}\longrightarrow M\longrightarrow0.
\tag{2}
$$

The displayed ranks suppress only the known representation labels, not any copies of the generators or relations. The first map is the actual Cartan relation map.

Choose the nondegenerate body form $y$. The actual exterior Lefschetz action gives injection

$$
y:M_{d-1}\longrightarrow M_d\qquad(d\le m)
\tag{3}
$$

and surjection when $d>m$. Define the complete quotient and annihilator

$$
R=M/yM,\qquad N=\operatorname{Ann}_M(y).
\tag{4}
$$

They are finite-length $T$-modules. The quotient is supported in degrees $0,\ldots,m$, and the annihilator in degrees $m,\ldots,2m$. Its bottom space is the actual middle primitive space

$$
P=N_m=\ker(y:M_m\longrightarrow M_{m+1}),
\qquad\dim P=p.
\tag{5}
$$

## The quotient resolution

Let $H_d=\dim M_d$, with $H_{-1}=0$. Before the second body syzygy enters, the accepted Hilbert function is

$$
H_d=(2c+1)\binom{d+2}{2}
-a\binom{d-s+1}{2}
\qquad(0\le d\le m),
\tag{6}
$$

where a binomial term from a negative relative degree is zero. Equation (3) therefore gives

$$
\dim R_d
=(2c+1)(d+1)-a\max(d-s,0)
\qquad(0\le d\le m).
\tag{7}
$$

In particular $\dim R_m=p$ and $\dim R_{m-1}=3p$. The latter includes the boundary $c=1$, where the first relation enters exactly at degree $m$.

Multiplying the finite Hilbert series in (7) by $(1-t)^2$ gives

$$
\boxed{
(1-t)^2\operatorname{Hilb}_R(t)
=(2c+1)-at^{s+1}+pt^{m+1}+pt^{m+2}.}
\tag{8}
$$

Reduction of (2) modulo $y$ gives a presentation of $R$ over $T$, so every first relation is generated in degree $s+1$. There is no constant dependence among those $a$ generators: equation (7) at degree $s+1\le m$ shows that the relation image has dimension exactly $a$ in that first degree. Hence the beginning of the minimal $T$-resolution is precisely

$$
T(-s-1)^a\longrightarrow T^{2c+1}\longrightarrow R.
\tag{9}
$$

Because $T$ has global dimension two, its next syzygy module is free. Its graded ranks are determined by the remaining positive terms in (8). This proves the exact minimal resolution

$$
\boxed{
0\longrightarrow
T(-m-1)^p\oplus T(-m-2)^p
\longrightarrow T(-s-1)^a
\longrightarrow T^{2c+1}
\longrightarrow R\longrightarrow0.}
\tag{10}
$$

The argument determines the complete shifts and multiplicities of the actual syzygy module. It does not replace its maps by generic matrices with the same dimensions.

## The annihilator resolution

The actual exterior pairing restricts to a perfect graded pairing on this full channel,

$$
M_d\times M_{2m-d}\longrightarrow\mathbb C,
\tag{11}
$$

with each of $x,y,z$ self-adjoint. One can obtain it directly by extracting the fixed symplectic isotypic factor from the nondegenerate top exterior pairing; the finite-dimensional body representation is self-dual. It follows that

$$
N_d\cong(R_{2m-d})^*.
\tag{12}
$$

In particular $N$ is the graded dual of $R$, reflected about degree $m$. Graded duality for the polynomial ring in two variables identifies this module with

$$
N\cong\operatorname{Ext}^2_T(R,T(-2m-2)).
\tag{13}
$$

Dualizing the actual resolution (10) therefore proves

$$
\boxed{
0\longrightarrow T(-2m-2)^{2c+1}
\longrightarrow T(-s-2c-1)^a
\longrightarrow T(-m)^p\oplus T(-m-1)^p
\longrightarrow N\longrightarrow0.}
\tag{14}
$$

Thus $N$ has exactly $p$ minimal generators in degree $m$ and exactly $p$ in degree $m+1$. Its first relations occur only in degree

$$
s+2c+1=m+c+1.
\tag{15}
$$

Choose any lift $Q\subset N_{m+1}$ of the quotient $N_{m+1}/T_1P$. Then the natural multiplication map

$$
T\otimes P\ \oplus\ T(-1)\otimes Q
\longrightarrow N(m)
\tag{16}
$$

is an isomorphism through relative degree $c$. More explicitly,

$$
\boxed{
N_{m+j}=T_jP\oplus T_{j-1}Q,
\qquad0\le j\le c,}
\tag{17}
$$

with both displayed multiplication maps injective; $T_{-1}=0$. In particular,

$$
\boxed{T_j\otimes P\hookrightarrow N_{m+j}
\quad(0\le j\le c),\qquad
\dim N_{m+j}=(2j+1)(s+1).}
\tag{18}
$$

The case $j=1$ is the joint injection of $xP$ and $zP$ used in the [uniform commutator theorem](body-commutator-rank.md). Equation (18) extends that injection to all binary products through degree $c$, with the complete body relations retained.

## The second generator space can be chosen canonically

Let $H$ denote the flavor Cartan operator with weights $2,0,-2$ on $x,y,z$. The exact character calculation in [the commutator theorem](body-commutator-rank.md) gives

$$
\operatorname{ch}_H P=D_s(t):=\sum_{i=0}^{s}t^{2s-4i},
\qquad
\operatorname{ch}_H N_{m+1}=(t^2+1+t^{-2})D_s(t).
\tag{19}
$$

The space $xP\oplus zP$ has weights congruent to $2s+2$ modulo four. Its complementary weight space in $N_{m+1}$ has weights congruent to $2s$ modulo four and character $D_s(t)$. Hence it gives a distinguished torus-stable choice

$$
\boxed{Q=(N_{m+1})_{H\equiv2s\ \mathrm{mod}\ 4},
\qquad\dim Q=s+1.}
\tag{20}
$$

The direct sum in (17), with this choice, is separated by the same weight congruence in every degree $j\le c$: the two summands have weights differing by two modulo four. Under the isomorphism $y^2$ from critical Lefschetz spin one to $N_{m+1}$, this $Q$ is exactly the kernel of the normalized multiplication commutator $[A,B]$.

The [cubic primitive theorem](primitive-cubic-map.md) also supplies an actual differential representative for this generator, using the flavor raising and lowering operators $E,F$ with $Ey=x$ and $Fy=z$:

$$
\boxed{Q=(zE-xF)P,\qquad
zE-xF:P\xrightarrow{\sim}Q.}
\tag{21}
$$

Indeed $y(zE-xF)p=0$ for $p\in P$. If $(zE-xF)p=0$, the triple $(-Ep,p,-Fp)$ is a Koszul cocycle whose chain-degree-two internal degree is $m+2<s+2c+2$, below the sole second-Tor degree. It must be $(xw,yw,zw)$ for $w\in M_{m-1}$. Then $p=yw$, which is incompatible with the direct middle Lefschetz decomposition unless $p=0$. Its image has the weight congruence in (20), and both spaces have dimension $p$. Therefore the two-variable free range has the explicit actual form

$$
\boxed{N_{m+j}=T_jP\oplus T_{j-1}(zE-xF)P
\qquad(0\le j\le c).}
\tag{22}
$$

## The two generator families split in every degree

The splitting is stronger than the free range in (22). On a homogeneous flavor weight vector of degree $d$ and weight $\mu$, consider the residue class

$$
\mu-2d\pmod4.
\tag{23}
$$

Multiplication by either $x$ or $z$ preserves this class. The first generator space $P$ lies in class $-2c$, and $Q$ lies in the other even class $-2c-2$. They generate $N$ by (14). Hence

$$
\boxed{N=N^P\oplus N^Q,\qquad
N^P=T\cdot P,\quad N^Q=T\cdot Q.}
\tag{24}
$$

This is an actual direct sum of $T$-modules in every degree. In particular, a binary relation never mixes the two generator families.

The actual first relation factor in (14) has flavor character $\chi_{2m+2}$ and degree $m+c+1$. Its weights split into $m+2$ weights in the $P$ residue class and $m+1$ in the $Q$ class. The last free factor has character $\chi_{2c}$ and degree $2m+2$, splitting into $c+1$ and $c$ weights respectively. These are the duals of the actual Cartan relation and bottom generator in (2); their flavor characters are unchanged by duality.

Projecting the exact resolution (14) to the two residue classes gives exact minimal resolutions

$$
\boxed{
0\longrightarrow T(-2m-2)^{c+1}
\longrightarrow T(-m-c-1)^{m+2}
\longrightarrow T(-m)^p
\longrightarrow N^P\longrightarrow0,}
\tag{25}
$$

$$
\boxed{
0\longrightarrow T(-2m-2)^c
\longrightarrow T(-m-c-1)^{m+1}
\longrightarrow T(-m-1)^p
\longrightarrow N^Q\longrightarrow0.}
\tag{26}
$$

The exact graded dimensions are therefore

$$
\dim N^P_{m+j}
=\begin{cases}
(s+1)(j+1),&0\le j\le c,\\
(c+1)(m+1-j),&c\le j\le m,
\end{cases}
\tag{27}
$$

$$
\dim N^Q_{m+j}
=\begin{cases}
(s+1)j,&0\le j\le c,\\
c(m+1-j),&c\le j\le m.
\end{cases}
\tag{28}
$$

Both expressions agree at $j=c$, and both modules vanish outside the displayed support. At the top degree $2m$, the two dimensions are $c+1$ and $c$, retaining the full $2c+1$-dimensional body socle.

After moving the bottom generator of each family to degree zero, their resolutions read

$$
\begin{aligned}
N^P(m):\quad
0&\longrightarrow T(-m-2)^{c+1}
\longrightarrow T(-c-1)^{m+2}
\longrightarrow T^p,\\
N^Q(m+1):\quad
0&\longrightarrow T(-m-1)^c
\longrightarrow T(-c)^{m+1}
\longrightarrow T^p.
\end{aligned}
\tag{29}
$$

For $c\ge2$, the second row has exactly the shifts and ranks of the first family with parameters $(s,c-1)$. This is a precise match of minimal resolutions; identifying their actual maps, or asserting an additional hidden group action, requires further proof and is not used here.

## Remaining use in the axial problem

Equations (10), (14), and (24)–(26) retain the complete actual two-variable maps and every primitive multiplicity. They distinguish the first primitive space and the next independent generator, split their generated modules, and locate the first binary relations exactly at degree $m+c+1$.

The [universal axial Schur calculation](axial-star-schur.md) only detects $xP\oplus zP$ in its ordinary central blocks at leading order. The additional generator space $Q$ and the deeper Lefschetz components remain. Identifying a subsequent actual Schur coefficient with an isomorphism involving these spaces requires its own calculation, with the moving kernel and all repair terms retained. The resolution alone does not make that inference.
