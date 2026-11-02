# Actual middle-body jets and their Hermite polynomial

Date: 2026-11-01. Status: the jet reconstruction, common-middle-vector gluing criterion, polynomial identity, and input redundancy below are proved from the accepted body maps. The actual star Schur slots have not been identified with these jets. No compound-rank conclusion is claimed.

The [entry](../ENTRY.md) was reread in full. Use the actual graded inverses and primitive projectors from [the repaired transfer](repaired-star-transfer.md), together with the [two-plane annihilator gap](body-middle-two-plane.md). The complete star Schur operator remains the one in the transfer note. No physical parameter instance or numerical rank is computed.

## Three actual body degrees

Let $M=M_{s,2c}$, with $c\ge1$, and put $m=s+c$. Write

$$
V=M_{m-1},\qquad Z=M_m,\qquad W=M_{m+1},
\qquad b=\dim V=\dim W.
$$

For $t\ne0$, let $f_t=x+ty$, and distinguish its two actual multiplication maps by

$$
\mu_t:V\xrightarrow{f_t}Z,
\qquad \nu_t:Z\xrightarrow{f_t}W.
$$

The map $A_t=\nu_t\mu_t=m_{f_t^2}$ is invertible, with inverse $G_t:W\to V$. Put $B_t=m_{yf_t}:V\to W$. The middle projector is

$$
\Pi_t=I_Z-\mu_tG_t\nu_t,
\qquad P_t=\operatorname{im}\Pi_t=\ker\nu_t.
\tag{1}
$$

Thus $Z=\mu_tV\oplus P_t$ and $\dim P_t=p=s+1$. These are decompositions of actual graded pieces; no linear form is inverted on the body ring.

The restriction $y:P_t\to W$ is injective. Indeed, if $\pi\in P_t$ and $y\pi=0$, then also $x\pi=f_t\pi-ty\pi=0$. The two-plane annihilator theorem applies in middle degree $m<s+2c$, so $\pi=0$.

## One value and derivative reconstruct a middle vector

For one fixed $\xi\in Z$, define

$$
q_t(\xi)=G_t\nu_t\xi\in V,
\qquad \pi_t(\xi)=\Pi_t\xi\in P_t.
$$

Then the exact decomposition is

$$
\boxed{\xi=f_tq_t+\pi_t.}
\tag{2}
$$

Differentiate only the scalar parameter $t$. The graded resolvent identity gives $G_t'=-2G_tB_tG_t$, hence

$$
\boxed{q_t'=-G_tB_tq_t+G_t y\pi_t.}
\tag{3}
$$

To see the final form, first differentiate $G_t\nu_t\xi$, then substitute (2) and use actual commutativity $y f_t=f_t y$ before normalization.

Consequently the first-jet map $\xi\mapsto(q_t,q_t')$ is injective at every nonzero node. The first component recovers the $f_tV$ coordinate; (3) and injectivity of $y|_{P_t}$ recover the primitive coordinate.

There is also an exact converse. Given arbitrary proposed data $q,r\in V$ at a nonzero node $t$, define

$$
\eta=A_tr+B_tq\in W.
$$

Then

$$
\boxed{
(q,r)=(q_t(\xi),q_t'(\xi))\text{ for some }\xi\in Z
\iff \eta\in yP_t.}
\tag{4}
$$

If (4) holds, the unique reconstruction is

$$
\boxed{
\pi=(y|_{P_t})^{-1}\eta,
\qquad \xi=f_tq+\pi.}
\tag{5}
$$

The inverse in (5) is an inverse onto the image of one injective finite map, not localization. Substitution into (2)–(3) proves both directions.

For several nodes $t_i$, proposed jets $(q_i,r_i)$ come from one common middle vector exactly when every local condition (4) holds and all reconstructed vectors

$$
\xi_i=f_{t_i}q_i+(y|_{P_{t_i}})^{-1}
\bigl(A_{t_i}r_i+B_{t_i}q_i\bigr)
\tag{6}
$$

are equal. This is a concrete gluing condition. The finite-degree formula for the resolvent alone does not imply it for independent source inputs.

## The primitive coordinate restores exact transport

Let $T_{ab}=G_aK_{ab}$ denote the mixed transfer from the accepted transfer note. A common middle vector has the exact two-component transition

$$
\boxed{
\begin{pmatrix}q_a\\\pi_a\end{pmatrix}
=
\begin{pmatrix}
T_{ab}&(a-b)G_a y|_{P_b}\\
(b-a)\Pi_a y&\Pi_a|_{P_b}
\end{pmatrix}
\begin{pmatrix}q_b\\\pi_b\end{pmatrix}.}
\tag{7}
$$

This follows by applying the two projections $G_a\nu_a$ and $\Pi_a$ to $\xi=f_bq_b+\pi_b$, using $f_b\pi_b=0$ and $\Pi_af_a=0$. The full transition (7) satisfies the cocycle identity because it is a change of coordinates on the same space $Z$.

Discarding its primitive coordinate produces precisely the retained defect

$$
T_{ab}T_{bc}-T_{ac}=-(a-b)(c-b)G_aD_b,
\qquad D_b=y\Pi_by.
\tag{8}
$$

Thus an ordinary transfer orbit cannot be identified with a common-input interpolation orbit without preserving these primitive terms or proving that their actual observations vanish.

## A concrete polynomial with two fixed inputs

To avoid confusion with the node parameter, let $a=t^{-1}$ in the rest of this section. On $V$ define the actual normalized operators

$$
A=(y^2)^{-1}xy,
\qquad X=(y^2)^{-1}x^2,
\qquad R=X-A^2.
$$

Let $N$ be the flavor raising operator satisfying $[N,y]=x$ and $[N,x]=0$, and put

$$
A(a)=e^{a\operatorname{ad}_N}A,
\qquad X(a)=e^{a\operatorname{ad}_N}X,
\qquad R(a)=X(a)-A(a)^2.
\tag{9}
$$

All exponentials terminate in the actual finite body representation. The critical flavor-weight bound gives $\deg A(a)\le2m-1$.

The following identities retain every primitive defect:

$$
\boxed{
A'(a)=X(a)-2A(a)^2,
\qquad A'(a)+A(a)^2=R(a),
\qquad G_tD_t=t^{-4}R(t^{-1}).}
\tag{10}
$$

For example, put $L(a)=I+2aA+a^2X$. Actual graded inversion and conjugation give

$$
A(a)=L(a)^{-1}(A+aX).
$$

Differentiating at $a=0$ gives $[N,A]=X-2A^2$, and conjugation gives the first identity in (10) at every $a$. The last follows by subtracting $G_tB_tG_tB_t$ from $G_ty^2$, using

$$
G_tB_t=t^{-1}I-t^{-2}A(t^{-1}).
$$

For fixed $u,v\in V$, define

$$
\boxed{P_{u,v}(a)=v+A(a)(u-av),\qquad \deg P_{u,v}\le2m.}
\tag{11}
$$

Its exact covariant derivative is

$$
\boxed{
(\partial_a+A(a))P_{u,v}(a)=R(a)(u-av).}
\tag{12}
$$

This is immediate from (10): the $-A(a)v$ derivative term cancels the $A(a)v$ term from multiplication by $A(a)$.

The polynomial is tied to an actual common middle vector, not merely to a formal operator orbit. Namely,

$$
\boxed{
\xi=xu+yv\in Z
\quad\Longrightarrow\quad
P_{u,v}(t^{-1})=tG_tf_t\xi=tq_t(\xi).}
\tag{13}
$$

To verify (13), $tG_tf_tx=A(a)$ and $tG_tf_ty=I-aA(a)$ follow from the same graded inverse identity. In particular the anchored transfer polynomial is the specialization $v=\gamma u$:

$$
P_{u,\gamma u}(t^{-1})=tT_{t\gamma}u.
$$

## The exact redundancy of the two-input polynomial

The map $(u,v)\mapsto xu+yv$ is onto $Z$. Under Frobenius duality, its cokernel is dual to the common annihilator of $x,y$ on $Z$, and that annihilator is zero by the two-plane gap. Thus every middle vector appears in (13).

This parameterization has a genuine kernel. Its exact form is

$$
\boxed{
P_{u,v}\equiv0
\iff xu+yv=0
\iff v=-Au\ \text{and}\ Ru=0.}
\tag{14}
$$

For the first equivalence, a zero polynomial gives both $q_t=0$ and $q_t'=0$ at any node, and the reconstruction theorem makes $\xi=0$. Conversely $\xi=0$ makes (13) zero.

For the last equivalence, multiplication of $xu+yv=0$ by $y$ gives $v=-Au$. Then $xu-yAu=\Pi_yxu$ is a middle primitive vector. Its $x$ multiple is $y^2Ru$. Since $x$ is injective on $P_y$ by the same two-plane gap, this primitive vector is zero exactly when $Ru=0$.

Equivalently, one can check the same statement directly from the rational expression above: after setting $v=-Au$,

$$
L(a)P_{u,-Au}(a)=aRu.
$$

The redundancy in (14) has dimension

$$
2b-\dim Z=b-p=b-(s+1).
\tag{15}
$$

Thus a Hermite vanishing argument for (11) cannot conclude $u=v=0$. It concludes that the represented middle vector is zero, with the nontrivial input redundancy (14) retained.

## The exact Hermite implication and the remaining star gap

Take $h>m$ distinct nonzero nodes $t_i$, and put $a_i=t_i^{-1}$. If one fixed pair $(u,v)$ satisfies

$$
P_{u,v}(a_i)=0,
\qquad R(a_i)(u-a_iv)=0
\quad\text{for every }i,
\tag{16}
$$

then (12) gives $P_{u,v}'(a_i)=0$. A polynomial of degree at most $2m$ cannot have $h>m$ distinct double roots unless it is zero. Hence (16) implies exactly the equivalent conditions in (14).

The ordinary Hermite jets of a common middle vector are explicitly related to its node derivatives by

$$
\boxed{
P(a_i)=t_iq_i,
\qquad P'(a_i)=-t_i^2q_i-t_i^3r_i.}
\tag{17}
$$

For arbitrary body-valued proposed polynomial jets $(v_i,w_i)$, there is also a finite exact test for belonging to one polynomial of degree at most $2m$. Define

$$
\lambda_i=\prod_{j\ne i}(a_i-a_j)^{-2},
\qquad \sigma_i=2\sum_{j\ne i}(a_i-a_j)^{-1}.
$$

Then the test is

$$
\boxed{
\sum_i\lambda_i\left[
a_i^r(w_i-\sigma_iv_i)+r a_i^{r-1}v_i
\right]=0,
\qquad 0\le r\le2h-2m-2.}
\tag{18}
$$

The term with $r=0$ has no second summand. To derive (18), divide the unique degree-$<2h$ Hermite interpolant by $\prod_i(a-a_i)^2$. Its partial fractions have double-pole coefficient $\lambda_iv_i$ and simple-pole coefficient $\lambda_i(w_i-\sigma_iv_i)$. Vanishing of the displayed leading Laurent coefficients at infinity is exactly the degree bound $2m$.

Equations (4)–(6) are stronger than this general polynomial test: they characterize the particular common-middle-vector polynomial family (13), including its actual primitive coordinate.

The missing step is still the actual star source. The Schur equation

$$
\mathsf S=\mathsf C-\mathsf H^*(\Lambda^2\mathsf A)^{-1}\mathsf H
$$

acts on $2h$ independent body-valued source slots and contains ordered quadratic inverses and their primitive defects. No identity here identifies those source slots with (17), proves their local range condition (4), proves the gluing (6), or proves the common-input form (11). Moreover, the chain propagation uses the third body form $z$, so it is not automatically a mixed transfer among the forms $x+t_i y$.

The note therefore supplies an explicit candidate jet model and exact compatibility tests. It also records the necessary quotient (14). It does not replace the actual star rows by Hermite conditions, and it proves no raw-compound injection or RC statement.
