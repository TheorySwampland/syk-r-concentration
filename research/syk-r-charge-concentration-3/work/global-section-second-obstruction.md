# The moving-line-value symbol of the global section equation

Date: 2026-10-28. Status: the polynomial reconstruction, its leading symbol, the necessary moving-kernel condition, and the coefficient-degree bound below are proved. Injectivity of that actual leading symbol is not proved. The new vanishing of every coefficient-linear universal multiplication syzygy is used as an input; it is not extended to higher-dimensional pencil kernels.

The unit [entry](../ENTRY.md) was read in full. This note retains one common global source section and the actual omitted coefficients. It uses no finite physical parameter enumeration or numerical rank certificate.

## Fixed actual line data

Use the notation and the inherited base and common-column injection open from [second-jet-compatibility.md](second-jet-compatibility.md). Thus

$$
\dim W=6s+2,\qquad D=L_W^s,\qquad s\ge2,
$$

$$
P=(\Lambda^{2s}W/\mathbb CD)\oplus
(\Lambda^{2s-1}W)^{\oplus2}\oplus\Lambda^{2s-2}W,
$$

$$
T=(\Lambda W/(D))_{4s},\qquad
C:Z\hookrightarrow T,\qquad \bar T=T/CZ,
$$

$$
A=\overline F_f,\qquad B=-\overline F_e,\qquad
J:P\hookrightarrow\bar T^2,\qquad Jp=(Ap,Bp).
$$

Fix the base and the two first coefficient layers, over a field $\mathbf k$ of characteristic zero. They may be generic over $\mathbb C$. The omitted coefficients alone vary in the actual space

$$
\mathcal E=
\Lambda^{2s-1}W\oplus
(\Lambda^{2s}W)^{\oplus2}\oplus\Lambda^{2s+1}W.
$$

Put

$$
K=\ker\bigl[(xA+yB):P\otimes S_1\longrightarrow\bar T\otimes S_2\bigr],
\qquad h=\dim_{\mathbf k}K.
\tag{1}
$$

The full line kernel, including its $z$ component, is canonically identified with $K$: the three $z$ coefficients are uniquely determined by the injective map $C$. In particular, write its source component as

$$
u=xu_0+yu_1.
$$

All coefficient spaces below are finite-dimensional vector spaces over $\mathbf k$. Statements of genericity in $\tau$ concern this actual $\mathcal E$, with the fixed actual line data retained.

## A polynomial matrix for the complete global equation

Let $\mathcal H$ be the space of first target derivatives, and let

$$
\mathcal V=\operatorname{Hom}(W,P)\oplus
\operatorname{Hom}(W,Z)^{\oplus2}.
$$

Write a member of $\mathcal V$ as $c=(\mathsf B,\mathsf E,\mathsf F)$. Applying the line map to its correlated first derivative defines

$$
\mathscr L:\mathcal V\longrightarrow\mathcal H.
$$

This map is injective by the first lemma of the second-jet note. The same triple controls every transverse direction; $\mathscr L$ does not permit an unrelated correction for each direction.

Use the canonical lift of the line value from that note. Its first target residual has the form

$$
R_\tau(k)=R^{(0)}(k)+R^{(1)}_\tau(k),
\tag{2}
$$

where $R^{(0)}$ includes the derivative of the canonical source lift and every fixed coefficient and source-frame term. The free term is linear in $\tau$ and equals

$$
R^{(1)}_\tau(k)(v,w)
=-(xv+yw)\sum_g\tau_g(xu_{g,0}+yu_{g,1}).
\tag{3}
$$

Choose a linear retraction $\pi:\mathcal H\to\mathcal V$ with $\pi\mathscr L=\operatorname{id}$, and let $q:\mathcal H\to\mathcal H/\operatorname{im}\mathscr L$ be the quotient. Define

$$
\Phi_\tau=qR_\tau,
\qquad
c_\tau(k)=-\pi R_\tau(k).
\tag{4}
$$

Then $\Phi_\tau(k)=0$ is equivalent to first compatibility, and, when it holds, $c_\tau(k)$ is the unique genuine first correction. Formula (4) also defines an affine-linear extension of that correction for every $k$, including those which are not first compatible. This extension is only a device for writing one polynomial matrix.

Let

$$
R_0=\Lambda W/(D,a_0,b_0,c_0,d_0),
\qquad
\mathcal C=\frac{W^*\otimes(R_0)_{4s-1}}{v(R_0)_{4s-2}}.
$$

Insert the extended correction from (4) into the exact expression

$$
\begin{aligned}
Q_\tau(k)(v)={}&\sum_g\bigl[
\iota_v(g_eu_{g,0})+\tau_g\mathsf B_g(v)
+\epsilon_g(g_f\mathsf E_g(v)-g_e\mathsf F_g(v))
\bigr]\\
&-sL_W^{s-1}D^{-1}\left(\sum_g g_0\mathsf B_g(v)\right),
\end{aligned}
\tag{5}
$$

where $D^{-1}:\Lambda^{4s+1}W\to\Lambda^{2s+1}W$ is the actual central Lefschetz inverse. Put $\widetilde\Theta_\tau(k)=[Q_\tau(k)]\in\mathcal C$. The extension agrees with the intrinsic second obstruction on $\ker\Phi_\tau$.

**Theorem.** The kernel of the single polynomial matrix

$$
\boxed{
\mathscr F(\tau):K\longrightarrow
(\mathcal H/\operatorname{im}\mathscr L)\oplus\mathcal C,
\qquad
k\longmapsto(\Phi_\tau(k),\widetilde\Theta_\tau(k))
}
\tag{6}
$$

is the restriction of the full global kernel section space. Its first block has degree at most one in $\tau$, and its second block has degree at most two.

**Proof.** First compatibility is precisely the first equation in (6), by the injectivity of $\mathscr L$. On its kernel the correction is genuine and unique. The exact second-jet theorem then identifies the second equation with existence of the hidden second correction and hence with the full global target equation. Restriction of a global kernel section to this line is injective, so the identification has no extra kernel. The degree statements follow from (2), (4), and (5). In particular, the only quadratic term in (5) is $\sum_g\tau_g\mathsf B_g^{(1)}(v)$. $\square$

Changing $\pi$ does not change the kernel of (6). More precisely, $\pi'-\pi$ vanishes on $\operatorname{im}\mathscr L$, so it factors through $q$. The correction changes by a fixed linear map applied to $\Phi_\tau(k)$. Formula (5) is linear in the correction, with coefficients of degree at most one in $\tau$. Therefore the second block changes by a polynomial map of degree at most one applied to the first block. This also proves the intrinsic nature of the leading system below.

## The actual leading symbol

Write

$$
\Phi_\tau=\Phi^{(0)}+\Phi^{(1)}_\tau,
\qquad
\widetilde\Theta_\tau
=\Theta^{(0)}+\Theta^{(1)}_\tau+\Theta^{(2)}_\tau.
$$

The first leading equation is exactly the corrected free equation from [joint-column-separation.md](joint-column-separation.md):

$$
\Phi^{(1)}_\tau(k)=0
\quad\Longleftrightarrow\quad
\left[(F_{v\tau}u_0,F_{v\tau}u_1)\right]=0
\text{ in }\bar T^2/JP
\quad\text{for every }v\in W.
\tag{7}
$$

Here $v\tau=(v\tau_g)_g$, with all four components taken from the same omitted tuple. When (7) holds, there is a unique map $\mathsf B^{(1)}_\tau:W\to P$ satisfying

$$
\boxed{
J\mathsf B^{(1)}_\tau(v)
=-(F_{v\tau}u_0,F_{v\tau}u_1).
}
\tag{8}
$$

Its two accompanying corrections are uniquely determined, in the actual target before division by $CZ$, by

$$
\begin{aligned}
C\mathsf F^{(1)}_\tau(v)
&=-\sum_gv\tau_gu_{g,0}-F_f\mathsf B^{(1)}_\tau(v),\\
C\mathsf E^{(1)}_\tau(v)
&=\sum_gv\tau_gu_{g,1}-F_e\mathsf B^{(1)}_\tau(v).
\end{aligned}
\tag{9}
$$

These are the $x^2$ and $y^2$ equations of one correlated first correction. They also give the mixed equation, so there is no independent mixed correction to choose.

On the kernel in (7), the second leading equation is the well-defined secondary map

$$
\boxed{
\mathcal S_\tau(k)
=\left[\sum_g\tau_g\mathsf B^{(1)}_{\tau,g}(v)\right]
\in\mathcal C.
}
\tag{10}
$$

The operator in (10) retains the uniquely determined nullhomotopy (8). It is not an ordinary second iterate of the binary-pencil coefficient action. The latter already vanishes after applying an action whose first value is zero.

The combined leading system

$$
\Phi^{(1)}_\tau(k)=0,
\qquad \mathcal S_\tau(k)=0
\tag{11}
$$

is independent of the chosen retraction. Indeed, on the kernel of the first leading block the difference of the degree-one corrections is zero, or equivalently the change of the quadratic block factors through $\Phi^{(1)}_\tau$.

**Sufficient criterion.** If (11) has only the zero solution for one actual omitted tuple $\tau$, then the generic full actual tuple with these fixed line data has no global kernel section.

One proof homogenizes the blocks of (6) to degrees one and two:

$$
\left(
t\Phi^{(0)}+\Phi^{(1)}_\tau,
t^2\Theta^{(0)}+t\Theta^{(1)}_\tau+\Theta^{(2)}_\tau
\right).
\tag{12}
$$

At $t=0$ this is (11). A nonzero full-column-rank minor there remains a nonzero polynomial. It gives an injective member with $t\ne0$, which after rescaling is an actual member of (6). Injectivity is open. Thus this is a sufficient actual degeneration test; it discards no term from the full equation at $t=1$.

## A necessary polynomial syzygy for a surviving global section

Suppose the generic actual omitted tuple has a nonzero global kernel section. Then (6) has a nonzero kernel over $\mathbf k(\mathcal E)$. Clearing denominators produces a nonzero polynomial line value

$$
k(\tau)=k_0(\tau)+\cdots+k_d(\tau),
\qquad
k_j\in K\otimes\operatorname{Sym}^j\mathcal E^*,
\qquad k_d\ne0.
\tag{13}
$$

The highest homogeneous terms of its two equations give

$$
\boxed{
\Phi^{(1)}_\tau(k_d(\tau))=0,
\qquad
\mathcal S_\tau(k_d(\tau))=0.
}
\tag{14}
$$

These are polynomial identities for one shared $k_d(\tau)$, not separate choices at each $v$, and not the assertion that a fixed vector of $K$ is killed by every omitted tuple.

The coefficient action from [pencil-generator-constraint.md](pencil-generator-constraint.md) makes the first identity particularly explicit:

$$
\boxed{
D_{v\tau}\,k_d(\tau)=0
\quad\text{for every }v\in W.
}
\tag{15}
$$

The action is linear over the coefficient field of the fixed line data, so it acts on the $K$ coefficients of $k_d$ and does not differentiate the omitted variables. If $\tau=\sum_\alpha z_\alpha\tau^{\alpha}$ and $k_d=\sum_{|I|=d}z^I k_I$, the precise coefficient relation is

$$
\sum_{\alpha:J_\alpha>0}
D_{v\tau^{\alpha}}\,k_{J-e_\alpha}=0
\qquad(|J|=d+1, v\in W).
\tag{16}
$$

For $d=0$, it reduces to a common kernel of all coefficient actions, since the $v\wedge\tau_g$ span the full one-layer coefficient space. For $d>0$, (16) permits cancellation between different coefficient vectors $k_I$. Spanning of coefficient directions does not remove those cancellations.

The common-source content of the second identity in (14) can be written without quotient notation. Let $\mathsf B_{d+1}(v;\tau)$ be the unique solution of (8) with $u_i=u_i(\tau)$ from $k_d$. It is linear in $v$ and homogeneous of degree $d+1$ in $\tau$. Then there must exist polynomial coefficients, homogeneous of degree $d+2$ in $\tau$, such that

$$
\boxed{
\sum_g\tau_g\mathsf B_{d+1,g}(v;\tau)
+\sum_g g_0G_g(v;\tau)
=v\beta(\tau)+D H(v;\tau).
}
\tag{17}
$$

Here

$$
G_g(v;\tau)\in\Lambda^{4s-1-d_g}W,
\qquad
\beta(\tau)\in\Lambda^{4s-2}W,
\qquad
H(v;\tau)\in\Lambda^{2s-1}W,
$$

and $G_g,H$ are linear in $v$. Equation (17) is exactly the vanishing in the actual Cartan quotient. Polynomial, homogeneous lifts exist because all quotient maps involved are fixed linear maps over $\mathbf k$. It supplies one hidden global source correction; arbitrary unrelated lifts for different $v$ are neither needed nor allowed.

A weaker necessary identity follows by wedging (17) with $v$:

$$
F_{v\tau}\mathsf B_{d+1}(v;\tau)=0
\quad\text{in }(R_0)_{4s}.
\tag{18}
$$

The full equation (17) is retained: a vector-Cartan cycle need not be a vector-Cartan boundary in $R_0$.

## A structured partial universal syzygy

There is a direct interpretation of the weaker cycle equation (18) which identifies the additional descent needed to use the full universal-linear theorem. Let $a=(g_f)_g$ and $b=(-g_e)_g$, so that $F_a=A$ and $F_b=B$. For an actual omitted tuple $\tau$, put

$$
\mathcal H_\tau
=\operatorname{span}\{a,b\}+\{v\tau:v\in W\}
\subseteq\mathcal A.
\tag{21}
$$

It has dimension at most $6s+4$, and it can equally be considered in the effective multiplication-map space after ineffective coefficient directions are removed.

**Theorem.** For a fixed $\tau$ and a line kernel $k=xu_0+yu_1$, the first leading equation (7) and the cycle equation (18) hold if and only if there is a coefficient-linear map

$$
L_\tau:\mathcal H_\tau\longrightarrow P
$$

satisfying

$$
\boxed{
L_\tau(a)=u_0,\qquad L_\tau(b)=u_1,
\qquad F_\theta L_\tau(\theta)=0
\quad(\theta\in\mathcal H_\tau).
}
\tag{22}
$$

When it exists, it is unique and

$$
L_\tau(v\tau)=\mathsf B^{(1)}_\tau(v).
\tag{23}
$$

**Proof.** Assuming (7), let $\mathsf B(v)$ be the unique paired lift (8). Prescribe the linear map on $\mathbf k^2\oplus W$ by

$$
(c,d,v)\longmapsto cu_0+du_1+\mathsf B(v).
$$

It descends to (21). In fact, if $F_{ca+db+v\tau}=0$, then the pencil equations and (8) give

$$
\begin{aligned}
A(cu_0+du_1+\mathsf B(v))
&=d(Au_1+Bu_0)=0,\\
B(cu_0+du_1+\mathsf B(v))
&=c(Bu_0+Au_1)=0.
\end{aligned}
$$

Injectivity of $J$ therefore kills this source vector. This also shows descent through ineffective coefficient directions.

The pencil equations give the diagonal and polarized identities on $\operatorname{span}\{a,b\}$. Equation (8) gives their mixed identities with $v\tau$. Finally, (18) is $F_{v\tau}\mathsf B(v)=0$. Polarizing it in $v$ gives

$$
F_{v\tau}\mathsf B(w)+F_{w\tau}\mathsf B(v)=0.
$$

Together these prove the full quadratic identity on $\mathcal H_\tau$. Conversely, polarizing (22) against $a$ and $b$ gives (8), and its diagonal on $v\tau$ gives (18). The same identities and $J$-injectivity force (23) and uniqueness. $\square$

For the homogeneous moving kernel in (14), this produces one rational family of partial universal syzygies $L_\tau$, with endpoints $u_i(\tau)$. Its scaling is consistent: $\mathcal H_{\lambda\tau}=\mathcal H_\tau$ and $L_{\lambda\tau}=\lambda^d L_\tau$. The actual Cartan boundary equation (17) is an additional condition on this family; (22) alone retains only its cycle condition.

This formulation does not replace $\mathcal H_\tau$ by the full coefficient space. A family of linear syzygies on the structured spaces (21), with moving endpoint values on their common pencil, is precisely the kind of partial data for which a further gluing or descent theorem is required.

## A bound on the omitted-coefficient degree

The moving syzygy in (13) can be chosen with a uniform finite degree bound in terms of $h$.

**Lemma.** Let $r$ be the generic rank of (6), and let $r_1$ be the generic rank of its first block. If $r<h$, there is a nonzero polynomial kernel vector of degree at most

$$
\boxed{2r-r_1\le2(h-1).}
\tag{24}
$$

**Proof.** Choose $r_1$ independent first-block rows and complete them to $r$ independent rows using the second block. Choose an invertible $r\times r$ column minor of these rows, and one further column. The signed maximal minors of the resulting $r\times(r+1)$ matrix give a nonzero kernel vector supported on those $r+1$ columns. Since the selected rows span the full row space over $\mathbf k(\mathcal E)$, this vector is in the kernel of every row. Each selected first-block row has degree at most one and each selected second-block row degree at most two; every minor has degree at most $r_1+2(r-r_1)=2r-r_1$. When $r=0$, a constant coordinate vector suffices. $\square$

Consequently, a nonzero generic global section forces a nonzero homogeneous solution of (14)--(17) for some

$$
0\le d\le2(h-1).
\tag{25}
$$

This is a bound on the degree of dependence on the actual omitted coefficient tuple, not a finite physical $(q,N)$ calculation. It does not bound $h$, and it does not itself exclude the polynomial solution.

## Scope of the universal-linear theorem

The new result in [grassmannian-normal-gap.md](grassmannian-normal-gap.md), with the separate derivation in [principal-order-descent.md](principal-order-descent.md), excludes a coefficient-linear map $L:\mathcal A\to P$ satisfying

$$
F_\theta L(\theta)=0
\quad\text{for every actual one-layer coefficient }\theta,
\tag{26}
$$

after the same actual base quotient. Its conclusion applies in every $s\ge2$ in the present setup.

If $h=1$, the rank-one descent theorem shows that a nonzero fixed pencil generator cannot be killed by every corrected free direction: otherwise it would give a forbidden $L$ in (26). The actual omitted directions have full span because the wedges $v\wedge\tau_g$ span each coefficient slot. Thus the affine first obstruction of that one generator is a nonzero polynomial in $\tau$ and cannot vanish generically. This excludes a generic global section on the $h=1$ branch. The branch $h=0$ is already empty by restriction injection.

For $h\ge2$, neither (15) nor (18) is the universal identity (26). There are two separate differences.

* The line value $k_d(\tau)$ can vary with $\tau$. Even its first equation is the polynomial syzygy (16), rather than a common constant kernel.
* Even when $d=0$, the transport furnished by (8) is only tested in (18) on coefficient tuples $\theta=v\tau$ with a common exterior factor. A quadratic identity on that spanning family is not automatically a quadratic identity on all of $\mathcal A$.

The second difference has a concrete ambient obstruction. On the critical coefficient slot, any degree-zero exterior derivation $\delta$ satisfies

$$
\tau_a\delta(v\tau_a)
=-v\bigl(\tau_a\delta(\tau_a)\bigr),
$$

because $\tau_a$ has odd degree. Its potential is a Cartan boundary for every $v,\tau_a$, while a general even form $\theta_a$ need not satisfy $\theta_a\delta(\theta_a)=0$. As explained in [quadratic-jet-separation.md](quadratic-jet-separation.md), such a derivation is not asserted to be an actual transport: it still has to factor through the same $J$ and actual base. It nevertheless prevents extending (18) to (26) merely by polarization or by spanning.

## Remaining statement

A surviving generic global section therefore requires $h\ge2$ and a nonzero homogeneous moving line value satisfying the simultaneous actual system (14)--(17), with the degree bound (25). It consequently supplies the structured partial universal syzygy (22), with its additional Cartan boundary compatibility. The new universal-linear theorem eliminates the rank-one branch but does not establish injectivity of this system.

One sufficient next theorem is injectivity of the leading system (11) over $\mathbf k(\mathcal E)$. It is a concrete statement retaining the full omitted tuple, the actual base quotient, one common source value, its unique paired first lift, and the Cartan class of its secondary product. Failure of that sufficient theorem would still leave the lower-degree terms in (6) available: leading-symbol survival alone does not construct an actual global section. No implication to universal RC is claimed beyond these exact reductions.
