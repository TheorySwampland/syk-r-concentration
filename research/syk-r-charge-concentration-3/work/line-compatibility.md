# Transverse compatibility of a line kernel

Date: 2026-10-28. Status: an exact first-order obstruction and sufficient generic-incidence criterion. Generic injectivity of the new obstruction is not proved. This gives a different possible route to four-coefficient levelness; universal RC remains unresolved.

The coefficients omitted by a fixed symplectic-line restriction enter its transverse derivative as independent parameters. A global degree-one kernel must satisfy these extra equations through the same actual base quotient. Thus proving injectivity of the restricted line map is sufficient but is not necessary for this geometric route.

## Actual line map

Use the setup and notation of [the dimension theorem](syzygy-geometry.md), and the inherited [symplectic-line reduction](https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09/problem/0039-syk-r-charge-concentration/attempt/20261027-primitive-detection/work/symplectic-line-pencil.md).

Let $U=\langle e,f\rangle\oplus W$ be symplectic, with $L=ef+L_W$, and let the four coefficient forms have degrees

$$
(d_a,d_b,d_c,d_d)=(2s+1,2s+2,2s+2,2s+3).
$$

Write each coefficient uniquely as

$$
g=g_0+e g_e+f g_f+ef\tau_g,
\qquad g\in\{a,b,c,d\}.
\tag{1}
$$

All components in (1) are independent coordinates in the full coefficient space. The fixed line uses only $g_0,g_e,g_f$; the remaining parameter space is

$$
\mathcal E=
\Lambda^{2s-1}W\oplus(\Lambda^{2s}W)^{\oplus2}
\oplus\Lambda^{2s+1}W,
\qquad \tau=(\tau_a,\tau_b,\tau_c,\tau_d).
\tag{2}
$$

Put $S=\mathbb C[x,y]$ and $T=(\Lambda W/(L_W^s))_{4s}$. Let

$$
M:P\otimes S_1\oplus Z\otimes S_2\longrightarrow T\otimes S_2,
\qquad M(u,z)=(xF_f-yF_e)u+Cz.
\tag{3}
$$

The base $C$ and the first layers $F_e,F_f$ are exactly the inherited exterior multiplication maps. In particular,

$$
Cz=\sum_g\epsilon_g[g_0z_g],\qquad
F_i u=\sum_g[g_i u_g],\qquad
(\epsilon_a,\epsilon_b,\epsilon_c,\epsilon_d)=(-1,1,1,-1).
$$

Assume $C$ injective and define

$$
\mathscr K=\ker M,\qquad \mathscr Q=\operatorname{coker}M.
\tag{4}
$$

These spaces depend on the fixed line data but are independent of $\tau$. Projection $(u,z)\mapsto u$ is injective on $\mathscr K$, because $C$ is injective.

## Symplectic transport

Use the symplectic form $\omega$ with $\omega(e,f)=1$, and let $\iota_v$ denote contraction by the covector $\omega(v,-)$ on $W$. For $v,w\in W$, define a symplectic infinitesimal transformation $R_{v,w}$ by

$$
R_{v,w}e=v,\qquad R_{v,w}f=w,
\qquad
R_{v,w}h=\omega(w,h)e-\omega(v,h)f\quad(h\in W).
\tag{5}
$$

One verifies $R_{v,w}(ef+L_W)=0$. The pairs $(v,w)$ give all tangent directions to the open family of nondegenerate two-planes at $\langle e,f\rangle$.

Act on the coefficient by $\exp(tR_{v,w})$ and keep the reference splitting fixed. Equivalently, this transports the opposite moving two-plane back to the reference plane. Since the Lefschetz form is preserved, the source and target quotient spaces in (3) stay fixed. Direct exterior differentiation of (1) gives

$$
\begin{aligned}
\dot g_0&=v g_e+w g_f,\\
\dot g_e&=\iota_w g_0+w\tau_g,\\
\dot g_f&=-\iota_v g_0-v\tau_g,\\
\dot\tau_g&=-\iota_v g_e-\iota_w g_f.
\end{aligned}
\tag{6}
$$

The last component does not enter $\dot M$, because $M$ itself omits $\tau_g$.

For $(u,z)\in\mathscr K$, the resulting first normal class is

$$
\mathcal N_{v,w}(u,z)=[\dot M_{v,w}(u,z)]\in\mathscr Q.
\tag{7}
$$

The brackets in (7) mean quotient by the image of the complete three-row map (3), including every base column and both first-layer actions. The derivative is explicitly

$$
\boxed{
\begin{aligned}
\dot M_{v,w}(u,z)
={}&\sum_g\epsilon_g[(v g_e+w g_f)z_g]\\
&-x\sum_g[(\iota_vg_0)u_g]
-y\sum_g[(\iota_wg_0)u_g]\\
&-(xv+yw)\sum_g[\tau_g u_g].
\end{aligned}}
\tag{8}
$$

Here $u_g\in\Lambda^{4s+1-d_g}W\otimes S_1$, so $\sum_g\tau_g u_g$ has exterior degree $4s-1$ and polynomial degree one. Its product with $xv+yw$ therefore lies in the exact target $T\otimes S_2$. The scalar $L_W^s$ relation in the first source component changes the last sum by a multiple of $L_W^s$, which vanishes after multiplication and projection to $T$.

## Necessary condition for a global section

Let $\mathcal K$ denote the kernel sheaf of the actual four-coefficient map on $\mathbb P(U)$, as in the inherited bundle reduction. For a global section

$$
\zeta\in H^0(\mathbb P(U),\mathcal K(1)),
$$

restrict to the reference line and express it in the splittings used in (3), obtaining $(u,z)\in\mathscr K$. Transporting $\zeta$ by $\exp(tR_{v,w})$ gives a differentiable family $(u(t),z(t))$ satisfying the transported coefficient equation. Its derivative is

$$
M(\dot u,\dot z)+\dot M_{v,w}(u,z)=0.
$$

Consequently every global section satisfies

$$
\boxed{(u,z)\in
\ker\left[
\mathscr K\xrightarrow{\mathcal N}
\operatorname{Hom}(W\oplus W,\mathscr Q)
\right],}
\tag{9}
$$

where $\mathcal N(u,z)(v,w)=\mathcal N_{v,w}(u,z)$. This is a necessary extension condition. No claim is made that satisfying it supplies a higher-order or global extension.

**Sufficient criterion.** Fix an actual coefficient tuple. If the map in (9) is injective on a nonempty open family of symplectic two-planes, then

$$
H^0(\mathbb P(U),\mathcal K(1))=0.
\tag{10}
$$

Indeed a global section restricts to zero on every line in this open family. Their union is dense in $\mathbb P(U)$, so the section of the source vector bundle is zero. On a locus where $M$ has locally constant rank, its kernel and cokernel vary as bundles and injectivity in (9) is open. It is therefore enough to prove (9) injective at one two-plane in the generic-rank open for the fixed tuple. The inherited top-injection hypothesis then converts (10) into four-coefficient levelness.

Unlike the original line test, this criterion permits $\mathscr K\ne0$. The independent omitted coefficients can obstruct every restricted kernel from extending transversely.

## Independent coefficient incidence

Fix the line data $g_0,g_e,g_f$, with $C$ injective. For $k=(u,z)\in\mathscr K$, define

$$
E_k:\mathcal E\longrightarrow
\operatorname{Hom}(W\oplus W,\mathscr Q),
$$

$$
\boxed{
E_k(\tau)(v,w)
=\left[(xv+yw)\sum_g\tau_g u_g(x,y)\right].}
\tag{11}
$$

Let $B_k$ be the class of the first two lines of (8). It depends only on the fixed line data and $k$. Then the complete normal condition is exactly

$$
E_k(\tau)=B_k.
\tag{12}
$$

Both sides are linear in $k$, and $E_k$ is linear in $\tau$. For a nonzero $k$, equation (12) is either inconsistent or imposes exactly $\rho(k)=\operatorname{rank}E_k$ independent affine conditions on the omitted coefficient tuple.

Let $\Sigma_\rho\subset\mathbb P(\mathscr K)$ be the constructible locus where $\rho(k)=\rho$ and $B_k\in\operatorname{im}E_k$. Then

$$
\boxed{\dim\Sigma_\rho<\rho\quad\text{for every occurring }\rho}
\tag{13}
$$

implies that generic $\tau\in\mathcal E$ makes (9) injective. For each rank stratum the incidence of solutions to (12) has dimension at most

$$
\dim\mathcal E-\rho+\dim\Sigma_\rho<\dim\mathcal E.
$$

There are finitely many ranks, so the bad projection has proper closure. Equivalently, the affine matrix $k\mapsto B_k-E_k(\tau)$ has full source rank on a nonempty open of actual omitted coefficients. This argument retains the full quotient $\mathscr Q$ throughout.

The stronger condition $\operatorname{rank}E_k\ge\dim\mathscr K$ for every nonzero $k$ would suffice, but is not required. The zero-rank compatible stratum must in particular be empty.

For a single-line existence proof of levelness, the fixed line data should additionally lie in the full family's maximal-rank open for $M$ and in the projection of the inherited top-injection open. These are nonempty open requirements on the line data. Maximal rank ensures the local constant-rank condition used after (10), regardless of the chosen omitted coefficients. The top-injection condition then holds on a nonempty open of its omitted-coefficient fiber, which intersects the normal-injection open supplied by (13). This prevents a rank-jumping special line from being treated as a generic restriction without justification.

## Concrete remaining obstacle

The new test uses coefficient directions that were absent from the line map. It isolates an explicit rank-stratum problem on the already restricted kernel $\mathscr K$, rather than demanding that $\mathscr K$ itself vanish.

The unresolved point is to control the ranks in (11) after quotienting by the complete image of $M$. Nonvanishing of the unprojected product $\sum_g\tau_g u_g$, or a rank estimate before taking this quotient, does not establish (13). Conversely, the inherited obstruction saying that a generic base absorbs small fixed target-test spaces does not show that (11) vanishes: these tests use every transverse vector and a cokernel depending on the same actual line data.

The forced degree-five kernel theorem does not itself supply (13), since it constrains higher polynomial degrees. It explains why a global extension test is a distinct route: short relations can be unavoidable after restriction, while their compatibility with independent omitted coefficients can still fail.

No finite exterior instance, numerical rank certificate, or independent audit of the inherited theorem is used here. The new proved content is the transported formula (8), the necessary global-extension condition (9), and the sufficient actual-coefficient incidence criterion (13). The ranks needed to conclude levelness remain open.

## Correction from maximal coefficient rank

The subsequent [constant-rank and constrained-jet theorem](transverse-separation.md) changes the generic interpretation of the proposed test. On the maximal-rank open of the actual linear family $M_{(g_0,g_e,g_f)}$, every actual coefficient direction $\Delta$ satisfies

$$
\Delta(\ker M)\subseteq\operatorname{im}M.
$$

Both the free omitted-coefficient term $E_k$ and the retained term $B_k$ are such coefficient derivatives. Consequently **$E_k=B_k=\mathcal N(k)=0$ for every actual kernel vector on that open**. If the generic line kernel is nonzero, its whole projectivization is the compatible rank-zero stratum of (13); if it is zero, the stratum is empty. The formulas and necessary implication above remain correct, but the interpretation that this unrestricted normal could eliminate global extensions while retaining a nonzero generic line kernel is withdrawn.

The vanishing identity can still be used as an algebraic restriction toward proving that the line kernel itself vanishes. It does not assert that a nonzero generic kernel exists.

A genuine global extension test must retain the derivatives of one global source section. The new note proves their exact correlated form and replaces the independent correction quotient by that smaller image. For the omitted coefficients, the resulting map is

$$
\tau\longmapsto
\left(v\longmapsto
\left[\left(v\sum_g\tau_g u_{g,0},
v\sum_g\tau_g u_{g,1}\right)\right]\right)
\in\operatorname{Hom}\!\left(W,
(\bar T\oplus\bar T)/\operatorname{im}(A,B)\right).
$$

It requires the same source preimage in both entries. Its actual rank and compatible rank-zero stratum remain unresolved. The source section is determined by its value and its first two transverse jets, as proved in the new note; arbitrary independently chosen normal corrections need not have those compatibility properties.
