# The clipped primitive chain in the actual pair pencil

Date: 2026-10-28. Status: the primitive-chain reduction, highest-source joint kernel, third quotient lowering, scalar compatibility identity, and full inhomogeneous preimage system below are proved. The rank of the joint kernel, positive-primitive G quotient, and complete-chain reachability remain open. Independent review pending.

The unit [entry](../ENTRY.md) was reread in full. This note continues the frozen [leading pair reduction](collision-pair-leading.md), for $q\ge3$ on $T_{3q}$. It keeps the same actual projected powers $J=\pi_{q-1}(W^{q-1})$ and $G=\pi_q(W^q)$, and all primitive preimages remain independent variables.

## Two actual deformed lowerings

The accepted ambient multiplication theorems give isomorphisms

$$
M_1=LJ:T_q\longrightarrow T_{2q},\qquad
M_2=L^3J:T_{q-1}\longrightarrow T_{2q+1}
$$

on one common generic actual-weight open. Define

$$
D_1=M_1^{-1}J:T_{q+1}\longrightarrow T_q,\qquad
D_2=M_2^{-1}L^2J:T_q\longrightarrow T_{q-1}.
\tag{1}
$$

Both satisfy $D_iL=I$ on the appropriate degree. In particular $D_1$ is the previous $D_J$.

The Riesz cross map $T_J:P_q\to P_{q-1}$ was defined by

$$
\mathcal F_{3q}(L^3JT_Jy\,t)=\mathcal F_{3q}(L^2Jy\,t)
\qquad(t\in P_{q-1}).
$$

For every $y\in P_q$ one has the exact equivalence

$$
\boxed{
L^3Jy=0,\ L^4JT_Jy=0
\quad\Longleftrightarrow\quad
D_2y\in P_{q-1},\ L^4JD_2y=0.}
\tag{2}
$$

On this subspace $D_2y=T_Jy$.

Indeed $M_2(D_2y-T_Jy)$ pairs to zero with $P_{q-1}$ by definition. Under the left conditions in (2), it also pairs to zero with $LT_{q-2}$, since its L multiple is $L^3Jy-L^4JT_Jy=0$. The ordinary decomposition $T_{q-1}=P_{q-1}\oplus LT_{q-2}$ and the Frobenius pairing force the difference to vanish. The reverse implication follows from the same definition and nondegeneracy on $P_{q-1}$.

Write

$$
\rho=\frac{q^2(2q+3)}{4(q+1)^3},\qquad
a=\frac{q+2}{2(q+1)},\qquad
b=\frac{q+2}{2(2q+3)}.
$$

The complete even leading kernel from the frozen reduction is consequently the exact primitive chain

$$
\boxed{
\begin{gathered}
u_+\in P_{q+1},\quad y\in P_q,\quad z=D_2y\in P_{q-1},\\
D_1u_+=y-\rho Lz,\qquad L^4Jz=0,\\
u=u_+-aLy+b\rho L^2z.
\end{gathered}}
\tag{3}
$$

This eliminates the separate Riesz projection $T_J$ without discarding its cross term. It does not assert the existence or uniqueness of a primitive preimage under either $D_1$ or $D_2$.

## The third lowering has one exact ambient obstruction

The pinned forced-kernel theorem gives

$$
\ker(L^5J:T_{q-2}\to T_{2q+2})=\mathbb C L^{q-2},
$$

$$
\operatorname{im}(L^5J)
=\mathcal H_J:=
\{v\in T_{2q+2}:\mathcal F_{3q}(L^{q-2}v)=0\}.
\tag{4}
$$

The image is a fixed hyperplane. Thus $L^5J$ induces an isomorphism

$$
\overline M_3:T_{q-2}/\mathbb C L^{q-2}\longrightarrow\mathcal H_J.
$$

For $x\in T_{q-1}$, the condition $L^4Jx\in\mathcal H_J$ is exactly $\langle J,x\rangle=0$, because

$$
\mathcal F_{3q}(L^{q+2}Jx)
=(-1)^{q-1}(q+2)!\langle J,x\rangle.
$$

Therefore the canonical third quotient lowering is

$$
\boxed{
D_3=\overline M_3^{-1}L^4J:
J^\perp\subset T_{q-1}\longrightarrow
T_{q-2}/\mathbb C L^{q-2},\qquad D_3L=[I].}
\tag{5}
$$

This quotient is necessary. There is no inverse of $L^5J$ on the unquotiented ambient space.

For every $y\in P_q$, not only those in (3),

$$
\boxed{D_2y\in J^\perp.}
\tag{6}
$$

To prove this, pair $M_2D_2y=L^2Jy$ with $L^{q-1}$. The resulting top coefficient is $\mathcal F_{3q}(L^{q+1}Jy)$, which is zero because the complement of $L^{q+1}J$ is a nonzero scalar multiple of $LJ$, orthogonal to the ordinary primitive y.

Hence the even chain can be written entirely in terms of deformed lowerings:

$$
D_1u_+=(I-\rho LD_2)y,\qquad
D_2y\in P_{q-1},\qquad
D_3D_2y=0.
\tag{7}
$$

The second map always lands in the domain of the third. The remaining condition is its primitive placement and its quotient kernel, not an unknown ambient rank.

## A joint kernel on the full highest primitive source

The auxiliary primitive fields in (3) can be removed without choosing a common preimage. Put

$$
R=D_2D_1:P_{q+1}\longrightarrow T_{q-1},\qquad
\eta=\frac{\rho}{1-\rho}
=\frac{q^2(2q+3)}{(2q+1)(q+2)^2}.
\tag{7a}
$$

For $x=u_+$, applying $D_2$ to $D_1x=y-\rho LD_2y$ gives

$$
z=\frac{Rx}{1-\rho},\qquad y=D_1x+\eta LRx.
$$

The domain of $D_3Rx$ is automatic: $M_2Rx=LJx$, so pairing with $L^{q-1}$ gives $\langle J,Rx\rangle=0$, since $L^qx=0$ for $x\in P_{q+1}$. Furthermore $L^4JRx=L^2Jx$. Hence the complete even leading kernel is isomorphic to the following actual joint kernel on the full highest primitive space:

$$
\boxed{
\mathcal X_J=\left\{x\in P_{q+1}:
fRx=0,\quad
fD_1x+\eta(q+2)Rx=0,\quad
L^2Jx=0\right\}.}
\tag{7b}
$$

The reconstruction is

$$
\boxed{
y=D_1x+\eta LRx,\qquad
u_0=-\frac{q+2}{2(q+1)}y,\qquad
u_- =\frac{q^2}{2(2q+1)(q+2)}Rx,\qquad
u=x+Lu_0+L^2u_-.}
\tag{7c}
$$

For the second equation of (7b), use the first to obtain $fLRx=(q+2)Rx$. Thus it is exactly the condition $fy=0$. The other two equations express the primitive placement of z and its quotient kernel. This is a joint kernel of specified correlated operators; it does not assert their generic independence.

## The full retained G quotient

Let $R_2=M_2^{-1}$. Since $L^2J=M_2D_2$, the complete fourth leading row is equivalent to

$$
\boxed{
D_2\beta=-c^{-1}R_2Gu,\qquad \beta\in P_q,\qquad
c=\frac{4q}{(q+2)^3(q+3)}.}
\tag{8}
$$

Every primitive preimage is allowed. Its ambiguity is exactly $\ker(D_2|P_q)$, which is the complete odd leading-kernel freedom. The condition that the right side belong to $D_2(P_q)$ remains; it is not replaced by its scalar projection.

There is nevertheless an exact shared-coefficient interpretation of that scalar projection. The actual raising identity gives $G=\pi_q(WJ)$, so

$$
\boxed{\langle G,y\rangle=\langle J,F_Wy\rangle,\qquad
F_W=\sum_i b_if_i.}
\tag{9}
$$

For u in (3), direct Frobenius pairing gives

$$
\boxed{
\langle J,R_2Gu\rangle
=\frac{1}{2(q+1)^2}\langle G,y\rangle.}
\tag{10}
$$

Indeed $M_2R_2Gu=Gu$; pairing with $L^{q-1}$ selects only the $GLu_0$ source component, and $u_0=-ay$. The factorials are
$\mathcal F(L^qGu_0)=(-1)^q q!\langle G,u_0\rangle$
and
$\mathcal F(L^{q+2}Jx)=(-1)^{q-1}(q+2)!\langle J,x\rangle$.

Because $D_2(P_q)\subset J^\perp$, equation (8) necessarily imposes $\langle G,y\rangle=0$. By (9), this is precisely the condition that $F_Wy$ lie in the domain of the third quotient lowering $D_3$. Thus the first scalar obstruction in the next J lowering is matched by the actual G row.

This does not settle the remaining image condition in (8). The vectors $R_2Gu$ and $F_Wy$ may both lie in $J^\perp$ without either belonging to $D_2(P_q)$.

## The terminal source-action condition

The [actual pair observation calculation](collision-pair-observation.md) identifies the terminal invariance condition $L^2Jfu=0$. On the full even leading kernel (3),

$$
\boxed{
L^2Jfu
=-\frac{q(q+2)^2}{4(q+1)^2}L^2Jy
=-\frac{q(q+2)^2}{4(q+1)^2}L^3Jz.}
\tag{11}
$$

The first equality follows from $fu=qu_0+2(q+1)Lu_-$ and the retained second-row relation. The second is the definition of $z=D_2y$. Since $L^3J:T_{q-1}\to T_{2q+1}$ is an isomorphism,

$$
\boxed{L^2Jfu=0\quad\Longleftrightarrow\quad z=0
\quad\Longleftrightarrow\quad u_-=0.}
\tag{12}
$$

Thus this proposed source invariance would remove the entire lowest primitive component of the leading even kernel. Equation (8) has not yet been proved to force that removal. It is a concrete additional compatibility condition, rather than a consequence of the first three leading rows.

In the highest-source coordinates (7b), the terminal-invariant branch is $Rx=0$. Its remaining even conditions reduce exactly to

$$
D_1x\in P_q\cap\ker D_2.
\tag{13}
$$

The condition $L^2Jx=0$ is then automatic. The fourth-row equation (8) remains in force.

## An exact inhomogeneous preimage system

The same ambient inverses give a uniform solver for the entire range condition $\mathcal A_1(u,\beta)=r$, where $r=(r_0,r_1,r_2,r_3)$ consists of all four target rows. This avoids fixing a common primitive preimage when passing to the next pencil coefficient.

Write $p=q+1$ and set

$$
A=\frac{p(q+2)}2,\qquad
\alpha_0=\frac{q^2}{4p},\quad
\beta_0=\frac{p^2}{2q+3},\quad
\delta_0=\frac{3q+4}{2(2q+3)},\quad
\lambda=\frac{q(q+2)^2}{8p^3}.
$$

Define actual target fields

$$
\bar r_0=r_0/c,\qquad
\bar r_1=-r_1/c,\qquad
\bar r_2=r_2/c,
$$

$$
h=A^{-1}M_1^{-1}\bar r_2,\qquad
s=M_2^{-1}\left(\bar r_1-\frac pA L\bar r_2\right),
$$

$$
v=\lambda^{-1}\left(
\bar r_0-A^{-1}L^2\bar r_2
-\frac{\delta_0}{\beta_0}L^4Js\right).
\tag{14}
$$

Then $\mathcal A_1(u,\beta)=r$ is equivalent to the following simultaneous primitive-preimage system:

$$
\boxed{
\begin{gathered}
y\in P_q,\qquad
\zeta=\beta_0^{-1}s-\rho D_2y\in P_{q-1},\\
L^3Jy=v,\qquad
x\in P_{q+1},\quad D_1x=h+y+L\zeta,\\
u=x-aLy-bL^2\zeta,\\
\beta\in P_q,\qquad
D_2\beta=c^{-1}M_2^{-1}(r_3-Gu).
\end{gathered}}
\tag{15}
$$

Here a,b are the fixed scalars in (3), and every permitted x, y and $\beta$ is retained.

For the derivation, the third row first gives $D_1x=h+y+L\zeta$ and the source reconstruction in (15). The second row becomes $\alpha_0D_2y+\beta_0\zeta=s$. Substitution into the first row uses $L^4JD_2y=L^3Jy$ and the nonzero scalar $\lambda$. The fourth row is exactly the last equation. Each step is reversible because only the accepted ambient isomorphisms $M_1,M_2$ and nonzero q-dependent scalars were inverted.

For the actual pencil at infinity, put $s_\infty=1/\tau$. Its formal source coefficients obey

$$
\mathcal A_1x_0=0,\qquad
\mathcal A_1x_{n+1}=-\mathcal A_0x_n.
\tag{16}
$$

Equation (15), with $r=-\mathcal A_0x_n$, is therefore the full next-step range/control problem. Explicitly the four right sides retain

$$
\left(
-H_0u_n,\
\frac{H_0fu_n+(fH_0)u_n}{2},\
-\frac{H_0f^2u_n+(fH_0)fu_n+(f^2H_0)u_n}{4}+G\beta_n,\
-H_0\beta_n
\right).
\tag{17}
$$

No one row is tested independently. The full homogeneous kernel may be added to every solution of (15), so all old-kernel controls remain available. This gives an exact recurrence in actual primitive preimage and quotient operators; it does not yet prove that the recurrence terminates or that every leading class extends.

No finite model instance, numerical exterior rank, RESULT edit, or commit was used.
