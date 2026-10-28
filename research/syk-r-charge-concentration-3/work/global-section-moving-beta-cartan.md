# The Cartan equation excludes the moving-beta first line

Date: 2026-10-28. Status: the remaining four-parameter moving-beta response from the actual first-compatibility normal form is excluded when the generic first kernel is one-dimensional. The argument uses the full affine first generator and its necessary leading Cartan equation. A moving correction in a higher-dimensional fixed first kernel is not covered.

The unit [entry](../ENTRY.md) was reread in full. The completed [moving-beta first-compatibility theorem](global-section-moving-beta-compatibility.md), [Grassmann-line slice calculation](global-section-rank-two-cartan.md), and fixed-cycle faithfulness are inputs. The actual base, first layers, all omitted coefficient slots, and unique joint-column lifts remain fixed throughout. No finite physical parameter instance or numerical exterior rank calculation is used.

## Actual residual source

Put $p=2s\ge4$. Use the notation and actual coefficient field of [the first-compatibility note](global-section-moving-beta-compatibility.md). The response has two fixed independent outputs and

$$
\lambda_i(k)=h_i\wedge\iota_{x(k)}\nu+d_i(k)\nu,
\qquad i=1,2,
\tag{1}
$$

where $R\subset W^*$ has dimension $p$, $\nu\in\Lambda^pR$ is nonzero, and $h_1,h_2$ are independent modulo $R$. Assume the full first-kernel incidence is dense in the fixed source $K\subseteq K_1$, and that the generic first kernel is a line.

The first-compatibility theorem excludes $\operatorname{rank}\gamma\ge3$ and the rank-one gamma cases with a nonzero vertical parameter. When the parameter image is a scalar line, the actual fixed-response theorem in [global-section-rank-two-cartan.md](global-section-rank-two-cartan.md) already excludes a generic global section. It therefore remains to treat

$$
V=G\oplus\mathbf k^2,
\qquad\dim G=2,
\qquad I=S\oplus S,
\qquad S=G^\perp\subset R,
\tag{2}
$$

where $\dim S=p-2$. The fixed first-compatible space $Z_c$ has dimension one less than the first corank, so here $Z_c=0$. The effective source is the entire actual source and has dimension $2p$. There are fixed linear maps

$$
e:V\longrightarrow K,
\qquad j:I\longrightarrow\ker\Gamma\subset K,
\qquad \mathsf c\circ j=\operatorname{id}_I.
\tag{3}
$$

In particular $j$ is injective, and its image is invisible to every homogeneous first direction. Its vectors need not be first compatible individually: their constant first images are exactly their $I$ coordinates.

Choose $R=R_0\oplus S$, with $R_0$ dual to $G$, and an alternating isomorphism $J:G\to R_0$ represented by a matrix satisfying $J^2=-I$. After the actual affine translation and fixed splitting established in the first-compatibility note, the independent relevant omitted coordinates are

$$
A_i|_G=(a_iJ,C_i),\qquad z=z_0+z_S,
\tag{4}
$$

where $C_i:G\to S$, $z_0\in R_0$, and $z_S\in S$. All other omitted coordinates stay free. Define

$$
u_\tau=(Jz_0,-a_1,-a_2),
\qquad
t_\tau=(C_1Jz_0+a_1z_S,\ C_2Jz_0+a_2z_S).
\tag{5}
$$

The exact first generator is

$$
\boxed{k_\tau=e(u_\tau)+j(t_\tau).}
\tag{6}
$$

The vector $u_\tau$ is linear and $t_\tau$ is quadratic in the translated omitted variables. On the open $z_0\ne0$, the quotient first matrix has rank three and kernel $\mathbf k u_\tau$. The full first kernel is exactly $\mathbf k k_\tau$. Moreover

$$
E_\tau e(u_\tau)=-t_\tau
\tag{7}
$$

in the fixed target $I\subset R\oplus R\oplus\mathbf k$.

## The genuine highest Cartan equation

Suppose this generic first line had a global extension. The exact second obstruction is linear in its source and polynomial of degree at most two in the translated omitted tuple. Since every global line value is a nonzero rational multiple of (6), its second obstruction vanishes on (6) itself.

The highest source in (6) is the nonzero quadratic invisible vector $j(t_\tau)$. Therefore the degree-four part of the full second equation is

$$
\boxed{\mathcal P_{j(t_\tau)}(\tau)=0.}
\tag{8}
$$

Here $\mathcal P_z$ is the actual fixed-source Cartan potential for an invisible source $z$. The unique correction associated with $j(t_\tau)$ is its actual transport through the same injective joint-column map. Thus (8) is extracted from the complete extension equation, with the affine constant and all lower-degree terms retained before taking degree four.

For every fixed invisible source $z$ and every vector $v$, the fixed-source identity gives

$$
v\,\mathcal P_z(\tau)=0
\quad\Longrightarrow\quad
F_{v\tau}T_z(v\tau)=0.
\tag{9}
$$

Only this necessary common-vector consequence of the Cartan potential will be needed.

## Every visible parameter supplies a whole affine fiber

Fix $t=(t_1,t_2)\in I$. For a visible parameter $u=(x,d_1,d_2)\in V$ with $x\ne0$, put

$$
\mathcal F_{u,t}=\{\tau:E_\tau e(u)=-t\}.
\tag{10}
$$

This is a nonempty affine space. Indeed, the exact free image from the first-compatibility note is

$$
I_{x,d}=\{(b_1,b_2,\epsilon):x(b_i)=d_i\epsilon\}.
$$

Since $t_i\in S=G^\perp$ and $x\in G$, the target $(-t_1,-t_2,0)$ always belongs to this image.

The fiber (10) meets $z_0\ne0$. Explicitly, take

$$
z_0=-Jx,\qquad a_i=-d_i,\qquad z_S=0,
\qquad C_i x=t_i.
\tag{11}
$$

The independent cross blocks $C_i$ can have the displayed values because $x\ne0$. Equations (5) give $u_\tau=u$ and $t_\tau=t$ at this point.

At every point of (10) with $z_0\ne0$, its quotient first equation says that $u$ is a nonzero scalar multiple of $u_\tau$. Write $u=a u_\tau$ with $a\ne0$. Equations (7) and (10) then give $t=a t_\tau$. By linearity in the source, (8) implies

$$
\mathcal P_{j(t)}(\tau)=0
\quad\text{on }\mathcal F_{u,t}\cap\{z_0\ne0\}.
$$

This open is nonempty by (11), hence dense in the affine fiber. Polynomial continuation therefore proves

$$
\boxed{\mathcal P_{j(t)}(\tau)=0
\quad\text{for every }\tau\in\mathcal F_{u,t},
\text{ every }u=(x,d)\text{ with }x\ne0.}
\tag{12}
$$

The fixed source is now $j(t)$; only the fibers and their visible labels vary.

## The projected fibers fill every generic vector slice

Choose $v\in W$ with $v|_S\ne0$. Then the functional $v|_R$ is not proportional to any nonzero $x\in G$, because every $x\in G$ annihilates $S$. Consequently $v$ does not vanish on the $(p-1)$-plane supporting $\iota_x\nu$, for every such $x$.

The two forms in (1), at a fixed $u=(x,d)$ with $x\ne0$, span a Grassmann line with that common $(p-1)$-factor. The exact affine form of the [Grassmann-line slice calculation](global-section-rank-two-cartan.md), equations (2)--(3), therefore gives

$$
\boxed{\rho_v(\mathcal F_{u,t})=
\{\theta\in\mathcal A_v:
\lambda_1(u)(\theta_a)=-t_1(v),\quad
\lambda_2(u)(\theta_a)=-t_2(v)\},}
\tag{13}
$$

where $\rho_v(\tau)=v\tau$ and $\mathcal A_v$ contains all four raw coefficient slots. This is a literal affine image calculation, before applying the prescribed actual quotients; the same actual quotient maps are used in (9).

For a generic $\theta\in\mathcal A_v$, one has $\nu(\theta_a)\ne0$, because $v|_R\ne0$. Choose any $x\in G\setminus\{0\}$ and set

$$
d_i=
\frac{-t_i(v)-(h_i\wedge\iota_x\nu)(\theta_a)}
{\nu(\theta_a)},
\qquad i=1,2.
\tag{14}
$$

This makes both equations in (13) hold. Hence the union of the projected fibers (13), as $u$ varies, contains the dense open $\nu(\theta_a)\ne0$ of the whole vector slice $\mathcal A_v$.

Combine (9), (12), and (13). For the same fixed invisible source $j(t)$,

$$
F_\theta T_{j(t)}(\theta)=0
$$

on that dense open, hence throughout $\mathcal A_v$ by polynomial continuation. The choices $v|_S\ne0$ are also dense, so

$$
\boxed{F_{v\tau}T_{j(t)}(v\tau)=0
\quad\text{for every }v,\tau.}
\tag{15}
$$

No independent mixed-input identity was inferred merely by spanning common-factor directions. Equation (15) is the exact common-vector identity supplied by the projected affine fibers.

## Actual contradiction and scope

Fixed-cycle faithfulness, proved through the actual product-factorization and derivation arguments in [global-section-derivation-closure.md](global-section-derivation-closure.md) and [global-section-cartan-codimension.md](global-section-cartan-codimension.md), makes (15) imply $j(t)=0$. Choose $t\ne0$ in $I=S^2$; such a vector exists since $p\ge4$. This contradicts $\mathsf c\circ j=\operatorname{id}_I$ from (3).

Thus the four-parameter residual first line cannot have a generic global extension. Together with the first-compatibility exclusions and the already proved scalar-response Cartan case, this proves:

**Theorem.** A moving-beta response of the form (1), with dense actual first-kernel image and one-dimensional generic first kernel, has no generic global kernel section.

The first-compatibility theorem continues to exclude gamma rank at least three for arbitrary first corank. The Cartan argument here uses first corank one precisely to obtain (8) from the full first generator (6). If $Z_c\ne0$, a global source can contain a moving $Z_c$ correction, whose highest Cartan term may cancel (8). No exclusion of that higher-corank cancellation is claimed.

No RESULT edit or commit was made.
