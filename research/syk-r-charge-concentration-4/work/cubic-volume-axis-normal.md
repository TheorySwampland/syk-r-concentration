# The complete normal at a cubic volume axis

Date: 2026-11-01. Status: the axis decomposition, complete first normal, and exact second response below have complete algebraic derivations; independent review is pending. The response formulas retain every primitive and boundary. No uniform injection or RC conclusion is claimed, and no finite physical instance or numerical rank is used.

The unit [entry](../ENTRY.md) was read in full. The exact [volume contraction](cubic-volume-contraction.md) and the accepted smaller-dimensional concentration setup are inputs. This note analyzes one actual specialization on its dense cubic coefficient chart.

## The actual axis

Let $\dim W=2p+1$, let $c\in\Lambda^3W$ be full generic, and assume the predecessor concentration required in the first-failure argument. Write

$$
H=H_c(W),\qquad
A=H^{p-1},\quad U=H^p,\quad T=H^{p+1}\simeq U^*,\quad H^{p+2}\simeq A^*.
\tag{1}
$$

All other degrees vanish. Choose an actual generic quadratic $\beta\in\Lambda^2W$ such that

$$
\beta:A\hookrightarrow T.
\tag{2}
$$

This injection follows from concentration for the full generic smaller even coefficient

$$
Y=c+x\beta\in\Lambda^3(W\oplus\mathbb Cx),
\qquad \dim(W\oplus\mathbb Cx)=2p+2.
$$

Put $M=H_Y$; it is supported in $[p,p+2]$. Add two more exterior generators $y,z$, fix $f\ne0$, and define the axis coefficient

$$
C_*=c+x\beta+fxyz.
\tag{3}
$$

The ambient dimension is $2p+4$, and the possible first-failure group is in physical degree $p$.

The six-copy differential from the volume contraction splits at $(B_1,B_2,B_3)=(\beta,0,0)$ into three actual subcomplexes. The distinguished block, on coordinates $(a_1,b_1)$, is

$$
\mathcal Z^k=E^{k-1}\oplus E^{k-2},\qquad
d_{\mathcal Z}=
\begin{pmatrix}-c&-f^{-1}\beta^2\\0&c\end{pmatrix},
\qquad E=\Lambda W.
\tag{4}
$$

The other two blocks, on $(a_2,b_3)$ and $(a_3,b_2)$, are shifted copies of the actual $Y$ complex, with harmless fixed signs. Thus their degree-$k$ cohomology is $M^{k-1}$.

The cone sequence of (4) gives, in every degree, the exact sequence

$$
0\longrightarrow
\operatorname{coker}\bigl(\beta^2:H^{k-5}\to H^{k-1}\bigr)
\longrightarrow H^k(\mathcal Z)
\longrightarrow
\ker\bigl(\beta^2:H^{k-2}\to H^{k+2}\bigr)
\longrightarrow0.
\tag{5}
$$

Consequently

$$
\boxed{H_{C_*}^p\simeq A,\qquad a\longmapsto[xa],}
\tag{6}
$$

and the full first target is

$$
H_{C_*}^{p+3}\simeq H^{p+3}(\mathcal Z)\oplus M^{p+2}\oplus M^{p+2},
\tag{7}
$$

where

$$
\boxed{0\longrightarrow A^*\longrightarrow H^{p+3}(\mathcal Z)
\xrightarrow{\ q\ }T\longrightarrow0.}
\tag{8}
$$

No splitting of the extension (8) is assumed. The two mixed blocks each contain the actual subspace

$$
Q:=T/\beta A\hookrightarrow M^{p+2},
\tag{9}
$$

coming from the left cokernel in the one-variable cone. The remaining quotient of each mixed block is $A^*$. In particular, (7) retains more than the two $Q$ channels.

## The two quadratic channels are the full first normal

For an arbitrary actual ambient cubic direction $\Gamma$, the first normal on (6) is the cohomology map

$$
N_\Gamma:A\longrightarrow H_{C_*}^{p+3},\qquad
a\longmapsto[\Gamma xa].
\tag{10}
$$

Full genericity of the body coefficient gives

$$
\Lambda^3W\,H=0.
\tag{11}
$$

For completeness, on a common open where the body cohomology ranks are constant, locally lift a cohomology class to a cycle $a(c)$. Differentiating $ca(c)=0$ in every cubic direction $\gamma$ gives $\gamma a=-c\,\partial_\gamma a$. Hence every such direction acts by zero in cohomology. This is an actual primitive identity, with incoming boundaries retained.

Decompose $\Gamma$ by its $\langle x,y,z\rangle$ degree. Every component containing $x$ kills $xa$ literally. A body cubic $\gamma$ also gives zero in (10), because $\gamma a=c\eta$ by (11) and $-x\gamma a=C_*(x\eta)$.

The only degree-two label term not containing $x$ is $yzv$, with $v\in W$. Up to its fixed exterior sign, it gives $xyz\,va$. This too is a boundary. Indeed $c(va)=0$, and the cubic form $\beta v$ acts trivially on $a$ by (11), so choose $\eta$ with $c\eta=\beta va$. Then

$$
C_*\left(f^{-1}va+f^{-1}x\eta\right)=xyz\,va.
\tag{12}
$$

Thus the only possibly nonzero first-normal components are the two independent actual coefficient directions $yD$ and $zE$, with $D,E\in\Lambda^2W$. With the fixed signs absorbed into the mixed-block identifications, put

$$
\psi_D:A\longrightarrow Q,\qquad
\psi_D(a)=Da\bmod\beta A.
$$

The complete first normal is exactly

$$
\boxed{
N_{D,E}:A\longrightarrow Q\oplus Q
\subset M^{p+2}\oplus M^{p+2},
\qquad a\longmapsto(\psi_Da,\psi_Ea).}
\tag{13}
$$

Its distinguished-block component in (8), and the two remaining $A^*$ quotients of the mixed blocks, are all zero. Formula (13) therefore describes the full ambient first normal, rather than just a selected subfamily of its directions.

## The first residual is an actual radical restriction

The one-variable cone identifies

$$
K_x:=\ker(x:M^p\to M^{p+1})=xA\subset M^p.
\tag{14}
$$

Multiplication by a quadratic $D$ on this subspace is literally

$$
D(xa)=x(Da\bmod\beta A)\in xQ\subset M^{p+2}.
\tag{15}
$$

Thus (13) is the pair of actual quadratic multipliers restricted to $K_x$. If

$$
P_0(M)=\bigcap_{D\in\Lambda^2(W\oplus\mathbb Cx)}
\ker(D:M^p\to M^{p+2}),
$$

then the common kernel of the entire projected family satisfies

$$
\boxed{x\bigcap_D\ker\psi_D=K_x\cap P_0(M).}
\tag{16}
$$

The terms containing $x$ automatically act as zero on $K_x$, so using all quadratics on $W\oplus\mathbb Cx$ or only the body quadratics gives the same restricted kernel. Neither (11) nor the known large unprojected action rank on $A$ proves (16) zero. The quotient by the actual image $\beta A$ is essential.

## The exact second response

Consider the genuine linear coefficient deformation

$$
C_\varepsilon=C_*+\varepsilon\delta,
\qquad \delta=yD+zE.
\tag{17}
$$

Let

$$
R=\ker\psi_D\cap\ker\psi_E.
\tag{18}
$$

For $a\in R$, choose a body cycle representative, body cycles $d,e$ of degree $p-1$, and actual primitives $u,v$ of degree $p-2$ satisfying

$$
Da=\beta d+cu,\qquad
Ea=\beta e+cv.
\tag{19}
$$

The cohomology classes of $d,e$ are uniquely determined by $a$, because (2) is injective. All choices can be made linearly on the finite-dimensional space $R$.

Set

$$
\alpha_0=xa,\qquad
\alpha_1=yd+ze+xyu+xzv.
\tag{20}
$$

Direct multiplication gives

$$
C_*\alpha_1=-\delta\alpha_0.
\tag{21}
$$

The second obstruction is therefore represented by

$$
\delta\alpha_1=yzF+xyzG,
\qquad
F=De-Ed,\quad G=Eu-Dv.
\tag{22}
$$

The complete compatibility identities are

$$
\boxed{cF=0,\qquad cG=\beta F.}
\tag{23}
$$

To pass (22) to the volume-contracted coordinates, subtract the actual boundary $C_*(G/f)$. The resulting representative is

$$
yzF-f^{-1}\beta F-f^{-1}x\beta G
=\mathcal I\bigl(-f^{-1}\beta G,F\bigr),
$$

where $\mathcal I$ is the corrected inclusion of the volume contraction. Thus the exact second response is

$$
\boxed{
S_{D,E}:R\longrightarrow H^{p+3}(\mathcal Z),
\qquad
a\longmapsto\left[\left(-f^{-1}\beta G,F\right)\right].}
\tag{24}
$$

Equation (23) verifies directly that this pair is a cycle for (4). This is the full second obstruction: it lies entirely in the distinguished block, while every first-normal image lies in the other two blocks of (7).

Changing a first lift by a $C_*$ cycle changes its second obstruction by a first-normal image; changing it by a boundary changes that obstruction by a boundary. Since the two indicated summands of (7) are disjoint, the distinguished-block class (24) is independent of all the choices in (19). This proves intrinsicness without deleting the primitives $u,v$.

## The second response has two retained components

The quotient map in (8) gives the canonical component

$$
\boxed{
qS_{D,E}(a)=[De-Ed]\in T.}
\tag{25}
$$

The target here is $T$ itself, not $T/\beta A$. In particular, even a nonzero value lying in $\beta A$ repairs the corresponding first-order residual. Where the partial inverses are defined, this is

$$
D\,\beta^{-1}(Ea)-E\,\beta^{-1}(Da),
\tag{26}
$$

with the inverse taken only on the actual subspace $\beta A$. No invariance of $R$ or of the common kernel (16) under these partial inverses is assumed.

When the class in (25) is zero, choose an actual primitive $\zeta\in E^{p-2}$ with $F=c\zeta$, and put

$$
\kappa=G-\beta\zeta\in E^p.
\tag{27}
$$

Equation (23) gives $c\kappa=0$. Subtracting the boundary of $(0,\zeta)$ in (4) leaves the other component of (24), namely

$$
\boxed{S_{D,E}(a)=-f^{-1}\beta[\kappa]\in A^*.}
\tag{28}
$$

This is the actual action $\beta:U\to A^*$, dual to (2). The primitive expression (27) is required. A vanishing commutator projection (25) does not imply that the full second response is zero.

If (25) is injective on $R$, or more generally if the full map (24) is injective, the actual deformation (17) eliminates the entire degree-$p$ axis defect for generic $\varepsilon$. Indeed, on a split finite complex the first differential of its formal transfer has rank (13); after eliminating it, the next surviving source is $R$ and its next differential is (24). Injectivity there gives a nonzero leading minor of the full differential on the original cohomology. The vanishing of degree-$p$ cohomology is an open rank condition, so the formal leading minor gives actual coefficients. This is a sufficient condition; its uniform hypotheses have not been proved.

## The next residual returns to the concentrated even module

The formulas also retain the next obstruction when $S_{D,E}(a)=0$. In that case choose $F=c\zeta$ as above and $\eta\in E^{p-1}$ with

$$
c\eta=\beta\kappa.
\tag{29}
$$

Then

$$
\lambda=\kappa+x\eta
$$

is an actual $Y$ cycle of degree $p$, and

$$
\alpha_2=-yz\zeta-f^{-1}\lambda
\tag{30}
$$

satisfies $C_*\alpha_2=-\delta\alpha_1$. Its next obstruction is

$$
\boxed{\delta\alpha_2=-f^{-1}(yD+zE)\lambda.}
\tag{31}
$$

Thus the third response returns to the two full mixed $M^{p+2}$ blocks, through the actual quadratic actions on the new concentrated-even class $[\lambda]\in M^p$. Its well-defined target is the appropriate quotient by the already retained first and second normal images. Changing the second lift can alter (31) by these earlier images; no preferred raw representative is asserted.

Equations (24)–(31) display a concrete alternating response: the first normal is the projected quadratic column, the second normal occupies the separate extension (8), and a surviving class returns to the actual even module at the next order. They do not give a termination or positivity theorem for that response.

## Remaining rank question

The first residual is an actual quadratic-radical restriction of the concentrated even predecessor, not a freely chosen subspace. Its exact second response retains both the partial-inverse expression in $T$ and the primitive $A^*$ component. A proof of uniform injection for (24), or control of the subsequent actual response (31), would advance the cubic propagation problem. The available unprojected action floor alone does not prove either assertion.
