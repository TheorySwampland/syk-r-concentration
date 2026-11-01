# The cubic axial normal reduces to one body operator

Date: 2026-11-01. Status: the full cubic coefficient and its induced kernel-to-cokernel map below have complete derivations; independent review is pending. For every positive even body label $M_{s,2c}$, the cubic normal has rank $4(s+1)$ when $h\ge2$. It kills the higher Lefschetz part after passage to the leading cokernel. This does not assert that the raw cubic coefficient kills that part, or that the whole compound is injective.

The [entry](../ENTRY.md) was read in full. The [quadratic axial Schur calculation](axial-star-schur.md) supplies the actual family, the complete auxiliary central space, and the primitive factorization. The [uniform body commutator theorem](body-commutator-rank.md) supplies the joint injectivity and surjectivity used below. The Markdown style skill is applied to this record. No finite physical-parameter enumeration or numerical rank computation is used.

## The complete cubic coefficient

Retain the notation

$$
\mathscr K(t)=D+tT+t^2V,\qquad
\mathcal P=\langle p_m=e_0\wedge e_m:0<|m|\le h\rangle,
$$

and put $G_Q=(D|_{\mathcal Q})^{-1}$. Every occurrence of $G_Q$ below includes projection to $\mathcal Q$. The central Schur complement has expansion

$$
\mathscr S(t)=t^2\mathscr S_2+t^3\mathscr S_3+O(t^4),
$$

with exact cubic coefficient

$$
\boxed{
\mathscr S_3
=-PVG_QTP-PTG_QVP+PTG_QTG_QTP.}
\tag{1}
$$

Operator order is right to left. In particular, the two products with $V$ cannot be omitted from the third-order reduction.

Write $k=h(h+1)$ and use the body notation $A,B,C,X,Z_0$ from the quadratic note. Define

$$
\begin{aligned}
E_-&=AC-BX-CA+XB-A^2B+BA^2,\\
E_+&=-AZ_0+BC-CB+Z_0A+AB^2-B^2A.
\end{aligned}
\tag{2}
$$

For $|m|>2$, substituting the auxiliary ladder coefficients into (1) gives

$$
\boxed{
\mathscr S_3p_m
=\frac{k(h+m)}2p_{m-1}E_-
+\frac{k(h-m)}2p_{m+1}E_+.}
\tag{3}
$$

There are no other output indices in this range. The auxiliary boundary $m=\pm h$ is already retained by the vanishing factor in (3).

Put

$$
D_{ij}=R_{ij}-T_iT_j,
\qquad T_x=A,\quad T_z=B,
\qquad
\alpha=\frac{k(h+2)}2,\quad
\beta=\frac{k(h-1)}2.
\tag{4}
$$

The complete exceptional coefficient table is

$$
\begin{aligned}
\mathscr S_3p_2
&=\alpha p_1(E_--AD_{xz})
+\alpha p_{-1}AD_{xx}
+\frac{k(h-2)}2p_3E_+,\\
\mathscr S_3p_{-2}
&=\alpha p_{-1}(E_+-BD_{zx})
+\alpha p_1BD_{zz}
+\frac{k(h-2)}2p_{-3}E_-,\\
\mathscr S_3p_1
&=\beta p_2(E_++D_{xz}B)
-\beta p_{-2}D_{xx}A,\\
\mathscr S_3p_{-1}
&=\beta p_{-2}(E_-+D_{zx}A)
-\beta p_2D_{zz}B.
\end{aligned}
\tag{5}
$$

Terms with nonexistent indices are absent; their coefficients vanish when $h=1$ or $h=2$ requires this. Equations (1), (3), and (5) retain every path through the auxiliary complement. They follow directly by applying $T,V$ to $e_i\wedge e_j$ and multiplying the intermediate complementary basis vector by $(4ij)^{-1}$. The [symbolic path calculation](axial_cubic_normal.py) implements exactly these three summands with symbolic $h,m$; it does not specialize the physical parameter.

The parity symmetry $p_m\mapsto(-1)^mp_m$ permits the changes of index in (3) and (5). It does not make the cubic normal vanish.

## One remaining body operator

Let $P_0$ be the actual middle Lefschetz primitive space in one complete module $M_{s,2c}$, with $c\ge1$. Define

$$
L_i=\Pi_0i:\mathcal B\longrightarrow P_0,
\qquad
R_i=(y^2)^{-1}i|_{P_0}:P_0\longrightarrow\mathcal B.
\tag{6}
$$

The exact quadratic defect identity is $D_{ij}=R_iL_j$. The uniform commutator theorem gives

$$
L=(L_x,L_z):\mathcal B\twoheadrightarrow P_0\oplus P_0,
\qquad
R=(R_x,R_z):P_0\oplus P_0\hookrightarrow\mathcal B.
\tag{7}
$$

Set

$$
\boxed{
W=AR_z-BR_x:P_0\longrightarrow\mathcal B,
\qquad
N=L_xB-L_zA:\mathcal B\longrightarrow P_0.}
\tag{8}
$$

Under the actual Frobenius pairings, $R_i=L_i^*$ and $A,B$ are self-adjoint. Hence $N=-W^*$. Substituting $D_{ij}=R_iL_j$ into (2), with the order of every factor preserved, gives

$$
\boxed{
E_-=WL_x+R_xN,
\qquad
E_+=-WL_z-R_zN.}
\tag{9}
$$

The range of $W$ lies in the critical spin-one part. Indeed,

$$
y^2W=y(xR_z-zR_x),\qquad
y^2(xR_z-zR_x)=xz-zx=0
\tag{10}
$$

as maps from $P_0$. Thus $y^3W=0$ at critical Lefschetz weight minus two, which singles out spin one. In particular, $N=-W^*$ kills the entire $J\ge2$ part.

Write

$$
I=\operatorname{im}(R_x,R_z),\qquad
K=\ker(L_x,L_z)\cap\mathcal B_{J=1}.
\tag{11}
$$

The complete character and the uniform commutator theorem give

$$
\dim P_0=s+1,\qquad
\dim I=2(s+1),\qquad
\dim K=s+1,
\qquad
\mathcal B_{J=1}=I\oplus K.
\tag{12}
$$

For clarity, the flavor weights of $P_0$ and $K$ are $2s,2s-4,\ldots,-2s$. Every weight of $I$ is congruent to $2s+2$ modulo four. The operator $W$ preserves flavor weight, so its range is in $K$. Thus its quotient map to $\mathcal B/I$ is just $W:P_0\to K$. The pairing restricted to each summand in (12) is nondegenerate, and

$$
\operatorname{rank}(N|_K)=\operatorname{rank}W.
\tag{13}
$$

The [uniform middle-crossing theorem](primitive-cubic-map.md) proves that $W:P_0\to K$ is an isomorphism for every $c\ge1$. Its argument uses the actual Koszul degree gap and retains the complete module. The cubic reduction below first establishes its exact dependence on $W$, before applying this input.

## Passage through the complete quadratic kernel

Let

$$
\mathcal N_3:\ker\mathscr S_2\longrightarrow\operatorname{coker}\mathscr S_2,
\qquad
v\longmapsto[\mathscr S_3v],
\tag{14}
$$

be the actual next obstruction. This quotient retains the first correction to a moving source: adding $tv_1$ changes the cubic output by $\mathscr S_2v_1$.

For $|m|>1$, the quadratic kernel on $p_m\otimes\mathcal B$ is $\ker L$, and its quadratic image is $I$. For the exceptional pair $(p_1,p_{-1})$, the quadratic map is a nonzero scalar times

$$
\binom{R_z}{-R_x}(L_x,-L_z).
\tag{15}
$$

Thus its complete kernel consists of pairs $(u,v)$ satisfying $L_xu=L_zv$, and its complete image is $\{(R_za,-R_xa):a\in P_0\}$.

For an interior source $p_m b$ with $|m|>2$ and $Lb=0$, equation (9) makes both outputs in (3) lie in $I$. They vanish in the corresponding quadratic cokernels. The only nonzero cubic normal can therefore involve the indices $\pm1,\pm2$.

For $b\in\ker L$, the source $p_2b$ gives, in the exceptional pair cokernel,

$$
\boxed{\mathcal N_3(p_2b)=\alpha[(R_xNb,0)],}
\tag{16}
$$

and the source $p_{-2}b$ gives

$$
\boxed{\mathcal N_3(p_{-2}b)=\alpha[(0,-R_zNb)].}
\tag{17}
$$

All other terms in the first two rows of (5) vanish or lie in the relevant quadratic image.

Conversely, for an exceptional kernel pair $(u,v)$ with $L_xu=L_zv$, the last two rows of (5) yield, in the $p_2$ and $p_{-2}$ cokernels,

$$
\boxed{
\mathcal N_3(u,v)
=\beta\bigl(-p_2WL_zu+p_{-2}WL_xv\bigr).}
\tag{18}
$$

Every omitted term in (18) lies in $I$. These omissions are made only after writing the full coefficient (5). In particular, the raw cubic coefficient contains terms such as $D_{xx}A$ and $AD_{xx}$; they cannot be erased by claiming that the raw coefficient has only spin-one input.

Equations (16)–(18) prove that $\mathcal N_3$ kills the complete $J\ge2$ portion of the quadratic kernel. The statement is about the induced normal, not about $\mathscr S_3$ itself.

## Exact rank of the cubic normal

Assume $h\ge2$, so the indices $\pm2$ exist and both scalars $\alpha,\beta$ are nonzero. Put $\rho=\operatorname{rank}W$.

The map

$$
(a,b)\longmapsto[(R_xa,-R_zb)]
\quad\text{in}\quad
(\mathcal B\oplus\mathcal B)/\operatorname{im}\binom{R_z}{-R_x}
\tag{19}
$$

is injective. If $(R_xa,-R_zb)=(R_zd,-R_xd)$, the joint injectivity in (7) first forces $a=d=0$ and then $b=0$. Therefore (16) and (17) together have rank $2\rho$.

The map from the exceptional kernel to $P_0\oplus P_0$ given by $(u,v)\mapsto(L_zu,L_xv)$ is surjective. Given $(a,b)$, joint surjectivity of $L$ permits $L_xu=0,L_zu=a$ and $L_xv=b,L_zv=0$, which also satisfy the exceptional kernel condition. Hence (18) has rank $2\rho$.

These two maps have disjoint auxiliary source sectors and disjoint auxiliary target sectors. Equations (3) and (5) leave no other contribution to (14). Consequently

$$
\boxed{
\operatorname{rank}\mathcal N_3=4\operatorname{rank}W
\qquad(h\ge2,\ c\ge1).}
\tag{20}
$$

For $h=1$, the indices $\pm2$ are absent and the cubic coefficient is zero. In the physical positive-label range considered here, the meaningful case is $h\ge2$.

Applying the uniform isomorphism $W:P_0\to K$ gives

$$
\boxed{\operatorname{rank}\mathcal N_3=4(s+1)
\qquad(h\ge2,\ c\ge1).}
\tag{21}
$$

This uses the middle-crossing theorem in addition to the quadratic commutator theorem. The full quartic obstruction still requires the moving kernel of both $\mathscr S_2$ and $\mathcal N_3$, including the complete first-order repair. Equation (21) does not establish full compound injection or RC.
