# The complete spin-body resolution and its critical Tor class

Date: 2026-10-28. Status: the all-channel Koszul homology, minimal resolution degrees, and critical base-change statement below are proved from the actual dual-pair action and Kostant's theorem. Independent review pending. No conclusion about the additional incidence map or universal RC is asserted.

The unit entry was reread in full. This is a new spin-body calculation; none of the preceding collision-pair observation criteria is transferred to it.

## The actual body module and grading

Let E be symplectic of dimension $2r$, let $H=\mathbb C^2$, and set $Z=E\otimes H$. The three invariant two-forms

$$
\mathfrak n=\omega_E\otimes\operatorname{Sym}^2H
\subset\Lambda^2Z
$$

act on $\Lambda Z$ by exterior multiplication. They commute, so this is an actual module over

$$
S=\operatorname{Sym}(\mathfrak n)
\cong\operatorname{Sym}(\operatorname{Sym}^2H).
\tag{1}
$$

Every generator of S has physical degree two. Exterior generators of Z have physical degree one. Write $\mathbb C=S/S_+$ for the residue field.

The creation operators, their symplectic contractions, and their commutators give the commuting $\mathfrak{sp}(E)\times\mathfrak{sp}_4$ action. The skew-duality decomposition, with its actual degree convention, is

$$
\Lambda Z
=\bigoplus_{\substack{a,b\ge0\\a+b\le r}}
V_{(2^a,1^b)}^{\operatorname{Sp}(E)}
\otimes M_{a,b}.
\tag{2}
$$

Put $s=r-a-b$. As an $\mathfrak{sp}_4$ representation, the multiplicity space has highest weight

$$
\nu=(s+b,s).
$$

Its actual $\operatorname{GL}(H)$ action is $\det^r$ times the Siegel-Levi action: the two Levi Cartan operators are exterior occupation minus r. Consequently the bottom generator space is

$$
U_0=\det^aH\otimes\operatorname{Sym}^bH
$$

in physical degree $d_0=2a+b$. The actual action and decomposition are detailed in [the body decomposition](spin-body-decomposition.md). The duality and the complementary diagram convention are [Howe–Lavička–Lee–Souček, Definition 3.1 and Proposition 3.2](https://arxiv.org/pdf/1611.08473). The determinant twist is retained in every formula below.

## Complete Koszul homology

The Koszul complex computing $\operatorname{Tor}^S(\Lambda Z,\mathbb C)$ is exactly the Lie algebra homology complex of the abelian Siegel nilradical $\mathfrak n=\operatorname{Sym}^2H$. Its differential is the actual three-form action in (1). A Koszul wedge generator has physical degree two, so the differential preserves total physical degree.

For each channel in (2), define the following $\operatorname{GL}(H)$ modules and degrees:

$$
\boxed{
\begin{array}{c|c|c}
i&U_i=\operatorname{Tor}_i^S(M_{a,b},\mathbb C)&d_i\\ \hline
0&\det^aH\otimes\operatorname{Sym}^bH&2a+b\\
1&\det^aH\otimes\operatorname{Sym}^{\,2s+b+2}H&2r-b+2\\
2&\det^{a+b+1}H\otimes\operatorname{Sym}^{\,2s+b+2}H&2r+b+4\\
3&\det^{2r-a-b+3}H\otimes\operatorname{Sym}^bH&4r-2a-b+6.
\end{array}}
\tag{3}
$$

Every displayed Tor module is concentrated in the single indicated physical degree; there is no further homology. The full answer is

$$
\boxed{
\operatorname{Tor}_i^S(\Lambda Z,\mathbb C)
=\bigoplus_{a+b\le r}
V_{(2^a,1^b)}^{\operatorname{Sp}(E)}\otimes U_i.}
\tag{4}
$$

### Derivation of the four weights

Choose the $C_2$ roots $\alpha_1=e_1-e_2$, $\alpha_2=2e_2$. The Siegel Levi has root $\alpha_1$, the nilradical has roots $2e_1,e_1+e_2,2e_2$, and $\rho=(2,1)$. Write $\nu=(m,n)=(s+b,s)$.

Kostant's theorem computes cohomology by the Levi-dominant dot weights. Its original statement is [Kostant, Theorem 5.14](https://people.tamu.edu/~jml/kostant61.pdf); the homology dual convention is also explicit in [Sam, Theorem 2.1](https://arxiv.org/html/1307.1901v2#S2.Thmtheorem2.1).

There is one relevant Weyl element in each length $0,1,2,3$. Applying the signed permutations to $(m+2,n+1)$ and subtracting $\rho$ gives

$$
\begin{array}{c|c|c}
i&w(\nu+\rho)&\text{cohomology Levi highest weight}\\ \hline
0&(m+2,n+1)&(m,n)\\
1&(m+2,-n-1)&(m,-n-2)\\
2&(n+1,-m-2)&(n-1,-m-3)\\
3&(-n-1,-m-2)&(-n-3,-m-3).
\end{array}
\tag{5}
$$

Every finite-dimensional $\mathfrak{sp}_4$ representation is self-dual. Homology dualizes the Levi weight, sending $(u,v)$ to $(-v,-u)$. Finally add $(r,r)$ for the actual determinant twist. The resulting homology weights are

$$
(a+b,a),\quad
(2r-a-b+2,a),\quad
(2r-a+3,a+b+1),\quad
(2r-a+3,2r-a-b+3).
\tag{6}
$$

Their sums are precisely the physical degrees in (3), and their differences give the symmetric powers there. This proves the grading as well as the module identity.

## The actual minimal resolution

Let $S(-d)$ mean that its generator is placed in physical degree d; the representation factor is not counted a second time in that notation. The actual minimal free resolution of each channel has terms

$$
\boxed{
0\longrightarrow S(-d_3)\otimes U_3
\longrightarrow S(-d_2)\otimes U_2
\longrightarrow S(-d_1)\otimes U_1
\longrightarrow S(-d_0)\otimes U_0
\longrightarrow M_{a,b}\longrightarrow0.}
\tag{7}
$$

This follows from (3): the generators of a minimal free resolution are its Tor spaces. In relative standard S degree, with the bottom physical degree $2a+b$ removed, the shifts are

$$
\boxed{0,\ s+1,\ s+b+2,\ 2s+b+3.}
\tag{8}
$$

The corresponding ranks are

$$
\boxed{b+1,\ 2s+b+3,\ 2s+b+3,\ b+1.}
\tag{9}
$$

Thus the three differential degrees are $s+1,b+1,s+1$ in S degree. These are the minimal resolution terms of the actual module; they do not authorize replacing the differentials by generic equivariant matrices.

The complete first relation is explicit. Choose a symplectic basis $e_i,f_i$ of E and a basis $u,v$ of H. Let $X\in S_1$ act as

$$
B_{11}=\sum_{i=1}^r(e_i\otimes u)\wedge(f_i\otimes u).
$$

An actual joint highest vector for the bottom channel is

$$
\xi_{a,b}
=\bigwedge_{i=1}^a
\bigl((e_i\otimes u)\wedge(e_i\otimes v)\bigr)
\wedge\bigwedge_{i=a+1}^{a+b}(e_i\otimes u).
\tag{10}
$$

It is killed by the three lowering contractions. The occupied $e_i\otimes u$ factors leave exactly $s=r-a-b$ available symplectic slots for $B_{11}$. Hence

$$
\boxed{B_{11}^{\,s+1}\wedge\xi_{a,b}=0.}
\tag{11}
$$

In the free generator module, $X^{s+1}\otimes\xi_{a,b}$ is a nonzero highest vector of the Cartan component

$$
\det^aH\otimes\operatorname{Sym}^{2s+b+2}H
\subset S_{s+1}\otimes
\bigl(\det^aH\otimes\operatorname{Sym}^bH\bigr).
$$

By (3), that component generates the entire relation module. Thus (11), together with its $\operatorname{GL}(H)$ orbit and the fixed $\operatorname{Sp}(E)$ channel, is an exact presentation, not just a family of known relations. The higher relations are the actual syzygies of this presentation with the complete terms in (7).

For reference, the physical Hilbert series of the multiplicity space is

$$
\frac{t^{2a+b}}{(1-t^2)^3}
\left[
(b+1)-(2s+b+3)t^{2s+2}
+(2s+b+3)t^{2s+2b+4}
-(b+1)t^{4s+2b+6}
\right].
\tag{12}
$$

The invariant channel $a=b=0$ recovers the apolar algebra for the rth power of the discriminant quadratic, with first relation degree $r+1$. The other channels have earlier relations and cannot be replaced by that invariant algebra.

## Where body relations enter the critical degree

At physical degree $D=2r-k$, with $k\ge0$, the first relation term of channel $(a,b)$ can occur only when

$$
b\ge k+2.
\tag{13}
$$

For occurrence at that exact degree, one also needs $b\equiv k\pmod2$, since S raises physical degree by two. Its second and third resolution terms lie above $2r$ in every channel. Thus all low-degree body relations are now accounted for uniformly, including the noninvariant primitive channels.

## Exact critical base change to the scalar spin quotient

Put $h=r-1$, so the scalar spin construction has odd degree $q=2h+1$. Retain the accepted scalar quotient

$$
A_h=S/I_h,\qquad
I_h=\operatorname{Ann}(Q^{h-1}),
\tag{14}
$$

where the first and only minimal generator representation of $I_h$ is the harmonic Cartan component

$$
\operatorname{Sym}^{2h}H
\subset S_h.
\tag{15}
$$

In particular, $I_h$ is zero below physical degree $2h=2r-2$. The statements below use this actual scalar quotient and the actual module (1).

**Theorem.** For $r\ge2$, the critical graded Tor groups are

$$
\boxed{
\begin{aligned}
\operatorname{Tor}_1^S(\Lambda Z,A_h)_D&=0
&&\text{for }D<2r,\\
\operatorname{Tor}_1^S(\Lambda Z,A_h)_{2r}
&=V_{(1,1)}^{\operatorname{Sp}(E)}
\otimes\operatorname{Sym}^{2r}H,\\
\operatorname{Tor}_i^S(\Lambda Z,A_h)_D&=0
&&\text{for }i\ge2,\ D\le2r.
\end{aligned}}
\tag{16}
$$

Here $V_{(1,1)}^{\operatorname{Sp}(E)}=\Lambda^2_0E$ is the primitive two-form representation.

**Proof.** Tensor the actual resolution (7) with $A_h$. Its terms in homological degree at least two are zero in physical degrees at most $2r$, by (3).

For a fixed channel, scalar quotienting can change its zeroth free term in physical degree D only if

$$
2a+b\le D-(2r-2).
\tag{17}
$$

Its first free term can be present only if

$$
2r-b+2\le D.
\tag{18}
$$

When $D\le2r$, (17) and (18) can both hold only for

$$
D=2r,\qquad a=0,\qquad b=2.
\tag{19}
$$

Outside (19), either the first term is absent, or the relevant parts of the zeroth and first terms are unchanged from the exact S-resolution. The first differential is then injective in this degree because the second term is absent.

For (19), $s=r-2$ and the first relation is in relative S degree $s+1=r-1=h$. Its highest vector is $X^h\otimes\xi_{0,2}$. But $X^h$ is a highest vector of the actual scalar ideal generator in (15). Therefore the whole Cartan first-relation image lies in $I_h\otimes U_0$ and becomes zero after tensoring with $A_h$. The first free term in degree $2r$ is exactly $\operatorname{Sym}^{2r}H$, and there is no incoming second term. Multiplying by its fixed $\operatorname{Sp}(E)$ channel proves (16). $\square$

### A concrete representative

The nonzero class in (16) has a direct representative in the scalar Pfaffian resolution after body substitution. Take

$$
\xi_{0,2}=(e_1\otimes u)\wedge(e_2\otimes u)
$$

and tensor it with the scalar first-relation generator $X^h$. Its differential is

$$
B_{11}^{\,h}\wedge\xi_{0,2}=0,
$$

because there are only $r-2=h-1$ available symplectic slots. At physical degree $2r$, the scalar resolution's next free term has body degree zero, hence only the trivial $\operatorname{Sp}(E)$ type. It cannot bound this primitive two-form class. Its complete $\operatorname{GL}(H)$ highest component is the $\operatorname{Sym}^{2r}H$ in (16).

This representative identifies an actual cycle for a subsequent incidence calculation. It does not assert that an additional differential annihilates or detects it.

## Full scalar base change through the diagonal tensor action

The companion [derived tensor bridge](spin-body-derived-tensor.md) identifies the entire Tor group, not only its low-degree part, with the Koszul homology of the actual difference actions on $A_h\otimes\Lambda Z$. The scalar module $A_h$ is the invariant $\mathfrak{sp}_4$ representation of highest weight $(r-2,r-2)$, with physical Levi twist $\det^{r-2}$. Changing the sign of its three raising operators is conjugation by the Levi element $iI_H$, so it does not change the Levi weight convention.

For a fixed body channel $(a,b)$, decompose the ordinary finite-dimensional tensor product

$$
V_{(r-2,r-2)}^{\operatorname{Sp}_4}
\otimes V_{(s+b,s)}^{\operatorname{Sp}_4}
=\bigoplus_{m\ge n\ge0}
c_{a,b}^{m,n}V_{(m,n)}^{\operatorname{Sp}_4}.
\tag{20}
$$

The actual total Levi twist is now $\det^{\,2r-2}$. Apply the same four-weight calculation (5), with this twist in place of $\det^r$. Put $t_0=2r-2$. Each copy of $V_{(m,n)}$ contributes exactly

$$
\boxed{
\begin{array}{c|c|c}
i&\operatorname{GL}(H)\text{ representation}&
\text{physical degree}\\ \hline
0&\det^{t_0-m}H\otimes\operatorname{Sym}^{m-n}H&
4r-4-m-n\\
1&\det^{t_0-m}H\otimes\operatorname{Sym}^{m+n+2}H&
4r-2-m+n\\
2&\det^{t_0-n+1}H\otimes\operatorname{Sym}^{m+n+2}H&
4r+m-n\\
3&\det^{t_0+n+3}H\otimes\operatorname{Sym}^{m-n}H&
4r+2+m+n.
\end{array}}
\tag{21}
$$

Tensor these terms with $c_{a,b}^{m,n}$ copies of $V_{(2^a,1^b)}^{\operatorname{Sp}(E)}$ and sum over (20) and (2). This is an exact description of $\operatorname{Tor}_i^S(\Lambda Z,A_h)$ in every physical degree. It is the homology of the actual shared three-form actions; no scalar entries are chosen independently.

There is a useful explicit second-homology representative inside each actual tensor-product constituent. Let $\varepsilon_{11},\varepsilon_{12},\varepsilon_{22}$ be the Koszul generators for the difference-action root vectors of weights $2e_1,e_1+e_2,2e_2$. If $v_{(m,-n)}$ is the extremal vector of weight $(m,-n)$ in a copy of $V_{(m,n)}$ in (20), then

$$
\boxed{
\varepsilon_{11}\wedge\varepsilon_{12}
\otimes v_{(m,-n)}
}
\tag{21a}
$$

is its second-homology highest vector. Both root operators in its differential kill the coefficient vector because its first weight coordinate is already maximal. A boundary of the same weight would require a coefficient vector of weight $(m,-n-2)$ in homological degree three; that weight is absent from the first-coordinate-m face. Its Levi weight, after the actual twist, is $(t_0+m+3,t_0+1-n)$, agreeing with (21). This is a cycle for the actual difference action, once the tensor constituent is embedded; it does not replace that embedding by an unrelated copy of the representation.

The bound $m\le(r-2)+(s+b)\le2r-2=t_0$ follows from the highest first coordinate in the tensor product. Thus the determinant exponents in (21) are nonnegative. In particular the first Tor degree is at least $2r$, consistent with the direct low-degree computation (16).

Dominance $m\ge n\ge0$ gives the stronger all-channel gap

$$
\boxed{
\operatorname{Tor}_2^S(\Lambda Z,A_h)_D=0
\quad(D<4r),\qquad
\operatorname{Tor}_3^S(\Lambda Z,A_h)_D=0
\quad(D<4r+2).}
\tag{22}
$$

The same table shows that $\operatorname{Tor}_0$ vanishes above degree $4r-4$ and $\operatorname{Tor}_1$ is supported in $[2r,4r-2]$. Consequently every Tor group for $\Lambda Z$ is zero at physical degree $4r-1$.

These bounds use no tensor-product multiplicity calculation. The second-Tor bound is sharp: for the body channel $(a,b)=(2,0)$, the tensor product in (20) is $V_{(r-2,r-2)}\otimes V_{(r-2,r-2)}$ and contains the trivial representation. Its $i=2$ term is

$$
V_{(2,2)}^{\operatorname{Sp}(E)}
\otimes\det^{2r-1}H\otimes\operatorname{Sym}^2H
$$

in degree $4r$. The same trivial tensor constituent gives a third-Tor term in degree $4r+2$. These observations establish sharpness, not exhaustion of the terms at those degrees.

In particular the body groups in degrees $4r-1$ and $4r-2$ that can occur in the separate compound-transfer calculation have zero second Tor. Identifying those groups with any specific compound or incidence kernel remains the obligation of that calculation; (22) alone makes no statement about an additional differential.

## The spectator and the scope of nonflatness

If the body is enlarged to $W=Z\oplus\mathbb C\zeta$, where $\zeta$ has physical degree one and S still acts through the three forms in $\Lambda^2Z$, then

$$
\Lambda W=\Lambda Z\oplus\zeta\Lambda Z
$$

as S-modules. Every Tor group above acquires exactly a copy shifted by one physical degree. Thus the only higher Tor through physical degree $2r$ remains the class in (16); its spectator copy first occurs in degree $2r+1$. The second-Tor gap below $4r$ remains valid for $\Lambda W$, and its spectator contribution to second Tor in degree $4r-1$ is the already-vanishing body group in degree $4r-2$. In contrast, first Tor for $\Lambda W$ may have a spectator contribution in degree $4r-1$ from body degree $4r-2$.

The scalar free resolution therefore does not remain exact after substitution into the complete exterior body. The first failure in the stated range is precisely (16), not an unspecified possible Tor correction. The additional compound, incidence, or deformation map in the spin candidate must be analyzed on that actual representation and its concrete cycles. No conclusion about that map, the full candidate cohomology, or RC is obtained from this nonflatness statement alone.

No finite model instance, numerical rank certificate, independent audit, RESULT edit, or commit was used.
