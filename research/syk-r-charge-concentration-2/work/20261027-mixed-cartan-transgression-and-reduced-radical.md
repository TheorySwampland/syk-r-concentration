# Mixed Cartan transgression and reduced radical

Date: 2026-10-27. Author: Lacia research team.

Status: an exact reduction of the second mixed Cartan obstruction to the dual of the actual reduced constant secondary kernel, awaiting independent review. The compulsory principal pointwise kernel contributes no obstruction to this lift. The reduced kernel is retained; neither its vanishing nor surjectivity or vanishing of the transgression is asserted. The [unit entry](../ENTRY.md) was reread in full and the Markdown style skill was applied. No finite exterior instance, enumeration, or numerical rank calculation is used.

## Actual setup

Let $q=2s+3\ge5$ be odd and write

$$
R=W\oplus\mathbb Cz,\qquad
\dim W=3q-3,\qquad
E_R=\Lambda R,\qquad E_W=\Lambda W,
$$

$$
D=L^s,\qquad \gamma=\beta+z\alpha,\qquad
\deg\alpha=q-1,\quad \deg\beta=q.
$$

Retain the actual balanced cohomology and column:

$$
H=H_\gamma,\qquad A=H^q,\qquad B=H^{q+1},
\qquad D:B\twoheadrightarrow H^{2q-2}=A^*.
$$

Set

$$
K_D=\ker(D:B\to A^*),\qquad
\mathcal N=\operatorname{Ann}_H(D),\qquad
\mathcal M=H/\mathcal N.
$$

The established generator theorem gives $\mathcal N=E_RK_D$. In particular, $\mathcal N$ begins in degree $p=q+1$, and

$$
\mathcal N^{q+1}=K_D,\qquad
\mathcal N^{q+2}=H^{q+2}.
$$

The quotient $\mathcal M$ has only two layers,

$$
\mathcal M^q=A,\qquad \mathcal M^{q+1}=A^*,
$$

with actual vector action

$$
L_D(e):A\longrightarrow A^*,\qquad a\longmapsto Dea.
\tag{1}
$$

For an exterior module $V$, write

$$
H_z(V)^r=\frac{\ker[z:V^r\to V^{r+1}]}{zV^{r-1}}.
$$

All generic restrictions below are nonempty opens in the same actual coefficient space. Besides balancedness and column surjectivity, use the accepted [primitive lower gap](secondary-almost-lefschetz-injection.md#primitive-lower-gap), which supplies a nonempty unrestricted odd-coefficient open on which

$$
\beta:E_W^{q-2}\hookrightarrow E_W^{2q-2}.
\tag{2}
$$

Lower source degrees are also injective. We will also require that the rank of the pencil (1), as a function of $e\in R$, be locally constant at $e=z$. The nonemptiness of this restriction is justified below.

## The relative Cartan map

Let $\partial_W,\partial_R$ denote the Cartan differentials on divided powers. The actual conormal test space is

$$
\mathcal W_D
=\ker\!\left[
\partial_R:\Gamma^2R\otimes K_D
\longrightarrow R\otimes H^{q+2}
\right].
\tag{3}
$$

Its equality with the Cartan image from $\Gamma^3R\otimes A$ follows from the established vanishing $\operatorname{Tor}_2^{E_R}(H,\mathbb C)_{q+3}=0$, as in the [mixed-lift theorem](20261027-bottom-cartan-test-and-mixed-lift.md#bottom-joint-annihilator-test).

Put

$$
\mathcal Z=
\operatorname{Tor}_2^{E_W}(\mathcal N/z\mathcal N,\mathbb C)_{q+3}.
$$

Since $\mathcal N$ starts in degree $p=q+1$, there is no incoming Cartan term in this internal degree. Thus $\mathcal Z$ is exactly the space of tensors

$$
w_0\in\Gamma^2W\otimes K_D
$$

whose differential lies in $W\otimes zK_D$. Choose $w_1\in W\otimes K_D$ satisfying

$$
\partial_Ww_0+zw_1=0.
\tag{4}
$$

The second completion obstruction is

$$
[\partial_Ww_1]\in
\frac{H_z(\mathcal N)^{q+2}}{W H_z(\mathcal N)^{q+1}}.
\tag{5}
$$

This is the change-of-rings transgression

$$
d_2:
\operatorname{Tor}_2^{E_W}(\mathcal N/z\mathcal N,\mathbb C)_{q+3}
\longrightarrow
\operatorname{Tor}_0^{E_W}(H_z(\mathcal N),\mathbb C)_{q+2},
\tag{6}
$$

up to the fixed sign convention for the double complex. The target in (6) is written in its coefficient grading; its vertical homological degree contributes one further unit to the total internal degree $q+3$. Indeed, the Cartan complex over $E_R=E_W\otimes\Lambda(z)$ has vertical differential $z\partial_{y_z}$; equations (4) and (5) are its defining two-step zigzag.

Equivalently, (5) vanishes exactly when one can adjust $w_1$ and find $w_2\in K_D$ so that

$$
w=w_0+y_z w_1+y_z^{[2]}w_2\in\mathcal W_D.
\tag{7}
$$

There is no further completion row at divided-power degree two.

## Generic exactness for multiplication by the complement

Let $C=H_\beta(E_W)$. The gap (2) and exterior duality place its support in degrees $q-1,\ldots,2q-2$. On this interval, multiplication by $\alpha$ can be nonzero only from $C^{q-1}$ to $C^{2q-2}$. The one-variable cone for $\gamma=\beta+z\alpha$ gives

$$
0\longrightarrow
\frac{C^{j-1}}{\alpha C^{j-q}}
\longrightarrow H^j
\longrightarrow
\ker[\alpha:C^j\to C^{j+q-1}]
\longrightarrow0.
$$

Balancedness makes the endpoint map $\alpha:C^{q-1}\to C^{2q-2}$ an isomorphism. At the intervening degrees, multiplication by $z$ is the natural projection to $C^j$ followed by its inclusion in the next cone group. Therefore

$$
\boxed{H_z(H)^j=0\qquad(q<j<2q-2).}
\tag{8}
$$

In particular, (8) applies at $j=q+1,q+2$ for every $q\ge5$.

Apply $H_z$ to $0\to\mathcal N\to H\to\mathcal M\to0$. The two vanishings just stated identify the connecting map as an isomorphism

$$
\boxed{
\frac{A^*}{L_D(z)A}
\xrightarrow{\ \sim\ }H_z(\mathcal N)^{q+2},
\qquad [Db]\longmapsto[zb],\quad b\in B.
}
\tag{9}
$$

Define the pointwise spaces

$$
A_z=\ker[z:A\to B],\qquad
R_z=\ker L_D(z),\qquad
K_z=\ker[z:K_D\to H^{q+2}].
$$

Exactness at $H^{q+1}$ gives another exact sequence,

$$
\boxed{0\longrightarrow A_z\longrightarrow R_z
\xrightarrow{z}K_z\longrightarrow0.}
\tag{10}
$$

## The generic stationary-rank restriction

At a point where the rank of $L_D(e)$ is locally constant, a vector $a\in R_z$ extends locally in its kernel. Differentiating in a direction $e\in W$ yields

$$
L_D(e)a\in L_D(z)A.
\tag{11}
$$

Under (9), the class of $e(za)$ corresponds, up to sign, to $[L_D(e)a]$. Equations (10)--(11) therefore give

$$
WK_z\subseteq zK_D.
\tag{12}
$$

Consequently the quotient in (5) is simply $H_z(\mathcal N)^{q+2}$, identified with the cokernel in (9).

This stationary-rank condition holds on a nonempty coefficient open for the fixed complement $z$. To see this, take the maximum rank of $L_D(e)$ over all balanced coefficients and $e\in R\setminus W$. The stabilizer of $D=L^s$ contains all shears and rescalings of the complement and acts transitively on $R\setminus W$. It therefore moves a maximum-rank pair to one with $e=z$. A nonzero maximal minor then gives a nonempty coefficient open at fixed $z$, on which the rank is maximal and hence locally constant in $e$. Intersect this open with (2) and the established column and generator opens.

## The principal pointwise kernel

Use the balanced central inverse

$$
\Gamma=\gamma:E_R^{q-1}\xrightarrow{\sim}E_R^{2q-1}
$$

to define

$$
\kappa_z:A^*\longrightarrow A,\qquad
[u]\longmapsto[z\Gamma^{-1}(zu)].
\tag{13}
$$

It is well defined: a change $u\mapsto u+\gamma t$ changes $\Gamma^{-1}(zu)$ by $-zt$, which disappears after multiplication by $z$. Its values are literal $\gamma$-cycles killed by $z$. The perfect exterior pairing makes $\kappa_z$ self-adjoint, since $\Gamma^{-1}$ is symmetric on the even source degree $q-1$.

Moreover,

$$
\boxed{\operatorname{im}\kappa_z=A_z,\qquad
\ker\kappa_z=A_z^\perp.}
\tag{14}
$$

For surjectivity, represent $a\in A_z$ by a cycle. The equation $za=\gamma r$ has $r\in R$. Applying $z$ and using the lower $\gamma$-injection gives $r=\lambda z$. Thus $a+\lambda\gamma=zv$ for some $v\in E_W^{q-1}$, and $\beta v=0$.

Choose $t\in E_W^{2q-3}$ with $\beta t=\alpha^2v$. Such a $t$ exists because the right side is a top form on $W$ and multiplication by the nonzero $\beta$ surjects to that one-dimensional space. Then

$$
u=\alpha v+zt,\qquad \gamma u=0,\qquad zu=\gamma v.
$$

Hence $\kappa_z([u])=[zv]=a$. Self-adjointness proves the kernel assertion.

## The actual primitive identity

Take $w_0,w_1$ satisfying (4). Choose literal cycle representatives $B_0,B_1$ of their coefficients and their unique lower primitives

$$
DB_0=\gamma P_0,\qquad DB_1=\gamma P_1,
$$

where $P_0,P_1$ have exterior degree $q-2$ and Cartan degrees two and one. The first completion row lifts uniquely to

$$
\partial_WB_0+zB_1=\gamma C,
\qquad C\in W\otimes E_R^2.
\tag{15}
$$

Multiplying by $D$, retaining the odd signs of $\gamma$, and using balanced injection in exterior degree $q-1$ gives the literal identity

$$
\boxed{\partial_WP_0+zP_1+DC=0.}
\tag{16}
$$

Set

$$
c=\partial_WB_1,\qquad
r=\partial_WC,\qquad
p_c=-\partial_WP_1.
$$

Then $c$ is a literal cycle of degree $q+2$, and

$$
zc=\gamma r,\qquad Dc=\gamma p_c.
$$

Applying $\partial_W$ to (16) gives the additional exact equality

$$
\boxed{Dr+zp_c=0.}
\tag{17}
$$

By (8), choose a cycle $b\in E_R^{q+1}$ and $t\in E_R^2$ with

$$
zb=c+\gamma t.
$$

The lower $\gamma$-injection in degree three gives $r=zt$. Equation (17) now says $z(Dt+p_c)=0$, so $Dt+p_c=zh$ for some $h\in E_R^{q-2}$. Therefore

$$
zDb=Dzb=\gamma(p_c+Dt)=\gamma zh,
$$

and hence

$$
\boxed{\kappa_z([Db])=0.}
\tag{18}
$$

Under (9), $[Db]$ represents the second obstruction (5). Equations (14) and (18) show that it annihilates the entire compulsory pointwise principal kernel $A_z$.

## Reduced transgression target

The pencil $L_D(z)$ is alternating under the exterior pairing, so its image is $R_z^\perp$. Since $A_z\subseteq R_z$, equations (10), (14), and (18) give

$$
\frac{A_z^\perp}{L_D(z)A}
\cong(R_z/A_z)^*
\cong K_z^*.
$$

Thus the actual transgression (6) factors through the smaller target

$$
\boxed{
d_2^{\mathrm{red}}:
\operatorname{Tor}_2^{E_W}(\mathcal N/z\mathcal N,\mathbb C)_{q+3}
\longrightarrow K_z^*.
}
\tag{19}
$$

The induced inclusion of this target in $A^*/L_D(z)A$ is injective. Consequently the exact completion criterion is

$$
\boxed{
\mathcal W_D\longrightarrow
\operatorname{Tor}_2^{E_W}(\mathcal N/z\mathcal N,\mathbb C)_{q+3}
\xrightarrow{d_2^{\mathrm{red}}}K_z^*
}
\tag{20}
$$

with exactness at the middle term. The first map takes the $y_z^0$ component. No surjectivity of the last arrow is claimed.

Explicitly, the functional associated to the obstruction is

$$
za\longmapsto\operatorname{top}_R(Db\,a),
\qquad a\in R_z.
$$

It is independent of replacing $a$ by an element of $A_z$, by (18), and independent of replacing $Db$ by an element of $L_D(z)A$. Thus (19) retains the same actual coefficients and all permitted Cartan corrections.

## The remaining constant secondary kernel

Put

$$
M=(D:E_W^q\xrightarrow{\sim}E_W^{2q-3})^{-1}.
$$

On the gap open (2), there is an exact identification

$$
\boxed{
K_z\cong
\frac{\ker[\beta M\beta:E_W^{q-3}\to E_W^{2q}]}{\mathbb CD}.
}
\tag{21}
$$

To verify it, a class in $K_z$ can be represented by $zv$ with $\beta v=0$. Indeed, if a cycle $u+zv$ is killed by $z$ in cohomology, write $zu=\gamma(c_0+zc_1)$. The lower $\beta$-injection forces $c_0=0$, and an incoming $\gamma c_1$ removes $u$.

The condition $D[zv]=0$ has a unique primitive whose pure-$W$ component vanishes by the same lower $\beta$-injection. It is therefore equivalent to $Dv=\beta\eta$ for some $\eta\in E_W^{q-3}$, with a harmless fixed sign absorbed in $\eta$. Thus $v=M(\beta\eta)$ and $\beta M\beta\eta=0$. The only incoming boundary preserving the pure-$z$ representative is a scalar multiple of $z\beta$, corresponding exactly to $\eta\mapsto\eta+\lambda D$. This proves (21).

The kernel in (21) is the actual reduced constant secondary kernel of the [constant Schur reduction](20261027-constant-secondary-kernel-schur-reduction.md#constant-kernel). Its dimension or vanishing is not supplied by the present argument. At $q=5$, the full multiplier normal quotient is empty; (19)--(21) remain completion statements and assert no new normal direction.

The reduced target (19) removes the compulsory principal part from the relative lifting obstruction. Completing a test that detects the crossproduct still requires its class to lie in $\ker d_2^{\mathrm{red}}$, or an independent argument controlling this map on the desired test space. No such vanishing, normal-rank bound, or cubic elimination is asserted here.
