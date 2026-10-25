# Symplectic quotient socle and its forced subspace

Date: 2026-10-25. Author: Lacia research team.

Status: exact quotient-socle decomposition and necessary cycle-lifting conditions, awaiting independent review. The quotient by $(D,\gamma)$ has a large forced penultimate socle, so its vanishing cannot prove $G_D=0$. The forced subspace has an explicit Lefschetz lift, whose obstruction is constrained by an actual alternating operator on the even core. No vanishing of $G_D$ is proved.

The [unit entry](../ENTRY.md) was reread in full. No finite exterior instance, enumeration, or numerical rank calculation is used. The target is the final generator layer from the [fixed-column note](20261025-fixed-column-generator-layer.md), for the multiplier in the [odd maximal-power theorem](odd-maximal-power-rank.md).

## Symplectic quotient

Write

$$
q=2s+3\ge5,\qquad R=W\oplus\mathbb Cz,\qquad
\dim W=6s+6=3q-3,
$$

and let $L$ be wedge multiplication by a symplectic two-form on $W$. Put

$$
D=L^s,\qquad t=q-3,\qquad a=2q-4,
\qquad F=\Lambda W/(D),\qquad Q=\Lambda R/(D)=F\oplus zF.
$$

The top degree of $F$ is $a$, and the relevant components are

$$
\begin{aligned}
T&=F_a\cong L^{s-1}P_W^{q+1},\\
P&=F_{a-1},\qquad
U=F_t=\Lambda^{q-3}W/\mathbb CD,\\
V&=F_{t-1}=\Lambda^{q-4}W,\qquad
Z=F_{t-2}=\Lambda^{q-5}W.
\end{aligned}
\tag{1}
$$

All products below are products in the actual quotient $F$ unless explicitly lifted to $\Lambda W$.

Write the original coefficient as

$$
\gamma=\beta+z\alpha,
\qquad \beta\in\Lambda^qW,\quad\alpha\in\Lambda^{q-1}W.
$$

Assume balancedness and the actual good open of the maximal-power theorem, namely injectivity of

$$
\Phi:U\oplus V\longrightarrow T,
\qquad (u,v)\longmapsto\alpha u-\beta v.
\tag{2}
$$

This is precisely multiplication by $\gamma:Q_t\to Q_{2q-3}=zT$, after removing the factor $z$. Put

$$
\mathcal L=\alpha U+\beta V\subset T,
\qquad
P_{\mathcal L}=\{p\in P:Wp\subset\mathcal L\}.
\tag{3}
$$

Finally let $C=Q/(\gamma)=\Lambda R/(D,\gamma)$.

## Exact socle decomposition

**Theorem.** There is an exact sequence

$$
\boxed{
0\longrightarrow Q_t
\xrightarrow{\ \Phi\ }
\operatorname{soc}(C)_a
\longrightarrow
\frac{P_{\mathcal L}}{\alpha V+\beta Z}
\longrightarrow0.
}
\tag{4}
$$

The first map represents $\Phi(u,v)$ as a pure $W$-class in $Q_a=T\oplus zP$. In particular,

$$
\boxed{
\dim\operatorname{soc}(C)_{2q-4}
\ge\dim Q_{q-3}
=\binom{3q-2}{q-3}-1.
}
\tag{5}
$$

To prove this, observe that

$$
C_{a+1}=z(T/\mathcal L),
$$

while the incoming $\gamma$-boundaries in degree $a$ have components

$$
\gamma(v+zk)=\beta v+z(\alpha v-\beta k),
\qquad v\in V,\quad k\in Z.
\tag{6}
$$

Multiplication by $z$ sends $u+zp\in Q_a$ to $zu$. Multiplication by $x\in W$ sends it to $-zxp$, since $WT=0$. Thus the representatives of the degree-$a$ socle are exactly

$$
\mathcal L\oplus zP_{\mathcal L},
$$

modulo the boundary space (6).

The two subspaces $\alpha V$ and $\beta Z$ lie in $P_{\mathcal L}$. They are injective images and have zero intersection. Indeed, if $\alpha v=\beta k$ in $P$, multiplication by every $x\in W$ gives

$$
\alpha(xv)+\beta(xk)=0\quad\text{in }T.
$$

Injectivity of (2) forces $xk=0$ and $xv\in\mathbb CD$ for every $x$. The first condition gives $k=0$. If $xv$ were a nonzero multiple of $D$, then $xD=0$, contrary to the Lefschetz injection $L^s:W\to\Lambda^{q-2}W$. Hence $xv=0$ for every $x$ and $v=0$.

It follows from (6) that no nonzero pure $W$-class in $\mathcal L$ is a boundary. This proves the injection on the left of (4). After quotienting by that subspace, (6) identifies the remaining $z$-part modulo $\alpha V+\beta Z$, giving the right-hand quotient. The dimension in (5) follows from $Q_t=E_t/\mathbb CD$.

The forced subspace in (4) is not an optional boundary summand. It consists of nonzero socle classes in the actual quotient. Any identification of $G_D^*$ with this entire socle would therefore require a separate cycle-lifting argument and cannot follow from the quotient alone.

## Lefschetz representative of the forced subspace

Take a class in the forced copy of $Q_t$, and choose $u\in\Lambda^{q-3}W$, $v\in\Lambda^{q-4}W$. Its pure $W$-representative has the unique primitive form

$$
w=L^{s-1}\rho,\qquad \rho\in P_W^{q+1},\qquad
w=\pi_T(\alpha u-\beta v).
$$

Choose the unique $r\in\Lambda^{q-1}W$ and $h\in\Lambda^qW$ satisfying

$$
\alpha u-\beta v=w+Dr,
\qquad Dh=\beta u.
\tag{7}
$$

Existence and uniqueness use the Lefschetz injection on degree $q-1$ and the middle isomorphism $D:\Lambda^qW\to\Lambda^{2q-3}W$.

For $x\in W$, normalize the symplectic-dual contraction $\iota_{x^\sharp}$ by

$$
\Lambda(x\rho)=\iota_{x^\sharp}\rho,
$$

where $\Lambda$ is the Lefschetz lowering operator. The primitive decomposition gives

$$
x\rho=(x\rho)_{\mathrm{prim}}
+\frac1s L\iota_{x^\sharp}\rho.
$$

The first term is killed by $L^{s-1}$, including the endpoint where that primitive space is absent. Consequently the unique ambient solution of $Da_x=xw$ is

$$
a_x=\frac1s\iota_{x^\sharp}\rho.
\tag{8}
$$

Equation (7) also gives

$$
zw=\gamma(u+zv)-D(h+zr).
\tag{9}
$$

With universal vector $X=x+y_z z$, the following actual linear families therefore satisfy $Xw=Da(X)+\gamma p(X)$:

$$
\boxed{
\begin{aligned}
a(X)&=\frac1s\iota_{x^\sharp}\rho-y_z(h+zr),\\
p(X)&=y_z(u+zv).
\end{aligned}
}
\tag{10}
$$

Changing the lift $u$ by a scalar multiple of $D$ changes $h+zr$ by the corresponding multiple of $\gamma$, so the cycle condition on $a(X)$ is unchanged.

## Necessary cycle-lifting condition

For a quotient socle class to arise from $G_D^*$, its representatives must admit the actual cycle lifts from the fixed-column formulation. The families (10) give the necessary condition

$$
\boxed{\delta\bigl(\gamma a(X)\bigr)=0.}
\tag{11}
$$

Here $\delta=X\wedge$. To retain the boundary issue, suppose a lift is represented by $w'=w+DH+\gamma K$ and satisfies $Xw'=Dc(X)+\gamma k(X)$ with every $c(X)$ a cycle. Comparing with (10) gives an equation

$$
D\bigl(a(X)+XH-c(X)\bigr)=\gamma\,\ell(X).
$$

The strong row alignment supplied by (2) implies $a(X)+XH-c(X)$ is a scalar polynomial multiple of $\gamma$. Multiplication by $\gamma$ therefore gives $\gamma a(X)=X\gamma H$, which implies (11). This argument uses the actual cycle lift and does not replace it by the socle condition.

The coefficient of $y_z^2$ in (11) is

$$
-z\beta h=-z\beta D^{-1}(\beta u).
$$

Define the actual even-core operator

$$
\boxed{
M_\beta:\Lambda^{q-3}W\longrightarrow\Lambda^{2q}W,
\qquad M_\beta(u)=\beta D^{-1}(\beta u).
}
\tag{12}
$$

Every surviving class in the forced subspace must satisfy

$$
M_\beta(u)=0.
\tag{13}
$$

There is a sharper necessary condition on the pure $v$-part. When $u=0$, one has $h=0$ and $w+Dr=-\beta v$. The mixed $y_z$ coefficient in (11) gives $\beta(a_x+xr)=0$, while

$$
D(a_x+xr)=\beta(xv).
$$

Hence

$$
\boxed{M_\beta(xv)=0\qquad\text{for every }x\in W.}
\tag{14}
$$

If $v\ne0$, the literal map $W\to\Lambda^{q-3}W$, $x\mapsto xv$, has rank at least $\dim W-(q-4)=2q+1$. Therefore

$$
\dim\ker M_\beta<2q+1
\quad\Longrightarrow\quad
\text{the pure $v$-part has no nonzero cycle lift.}
\tag{15}
$$

Under the same corank condition, projection of the kernel of (11) on the forced subspace to $\ker M_\beta/\mathbb CD$ is injective. Its dimension is consequently at most $\dim\ker M_\beta-1$. No such corank hypothesis is asserted automatically.

## Actual meaning of the core operator

The form $M_\beta$ is alternating under the pairing between $\Lambda^{q-3}W$ and $\Lambda^{2q}W$. If $h_u=D^{-1}(\beta u)$, then

$$
\operatorname{top}(u'M_\beta u)
=\operatorname{top}(Dh_{u'}h_u),
$$

which changes sign when the two odd degree-$q$ forms are exchanged. Moreover $M_\beta(D)=\beta^2=0$. Thus it descends to an alternating form on $U=\Lambda^{q-3}W/\mathbb CD$.

Its kernel has an exact principal-cohomology interpretation:

$$
\boxed{
\ker M_\beta/\mathbb CD
\cong
\ker\left[D:H_\beta^q\longrightarrow H_\beta^{2q-3}\right],
\qquad [u]\longmapsto[D^{-1}(\beta u)].
}
\tag{16}
$$

Balancedness of $\gamma$ implies that the quotient coefficient $\beta$ injects through degree $q-2$: a lower quotient cycle would give a forbidden $\gamma$-cycle after multiplication by $z$. In particular the primitives in (16) are unique. The middle isomorphism for $D$ proves both directions, and the incoming boundary $\mathbb C\beta$ corresponds exactly to $\mathbb CD$.

Thus a low-corank estimate for (12) would be an actual even-core cohomology theorem. It cannot be supplied by treating (12) as a freely chosen alternating matrix.

## Remaining requirement

The socle in degree $2q-4$ has the forced subspace and the additional prolongation quotient displayed in (4). The cycle-lifting condition must control both. Equations (10)–(16) make its action on the forced subspace explicit and identify one potentially useful core corank bound. The quotient $P_{\mathcal L}/(\alpha V+\beta Z)$ and the remaining mixed cycle equations are still uncontrolled. No assertion that $G_D=0$, or that such vanishing would settle the restricted conormal bound, follows from this note.
