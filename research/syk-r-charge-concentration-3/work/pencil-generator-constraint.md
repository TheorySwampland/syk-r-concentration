# Coefficient action on actual pencil generators

Date: 2026-10-28. Status: the commuting action, rank-one descent, and its second-obstruction formula are proved below. Exclusion of the remaining actual universal syzygy is not proved. This note preserves the completed continuation of [joint-column-separation.md](joint-column-separation.md), without a generic arbitrary-matrix replacement.

The unit entry was reread in full. There is no finite parameter enumeration or numerical rank calculation. The objective remains universal RC; these results concern its actual four-coefficient line reduction.

## Generic coefficient field

Fix an actual base in the nonempty $C$-injective open, and retain the spaces $P$, $\overline T$ and the full one-layer coefficient space $\mathcal A$ from [the joint-column setup](joint-column-separation.md). Let $F_i:P\to\overline T$ be the actual multiplication maps associated with a basis of $\mathcal A$. Write two independent generic layers as

$$
A=\sum_i a_iF_i,\qquad B=\sum_i b_iF_i.
$$

Work over the coefficient field $\mathbb K=\mathbb C(a_i,b_i)$; the base may equally be included in a larger ground field, kept constant under the derivatives below. Put

$$
S=\mathbb K[x,y],\qquad N=xA+yB,
$$

$$
K_j=\ker[N:P\otimes S_j\to\overline T\otimes S_{j+1}],
\qquad
Q_j=K_j/(xK_{j-1}+yK_{j-1}),
\tag{1}
$$

with $K_{-1}=0$. These are the actual homogeneous minimal-generator spaces. The inherited common-column injection gives $K_0=0$ on the open under consideration. In particular, $Q_1=K_1$.

## Commuting coefficient action

Define, on rational coefficient sections with polynomial dependence on $x,y$,

$$
\mathscr D_i=y\partial_{a_i}-x\partial_{b_i}.
\tag{2}
$$

**Theorem.** The operators (2) induce $\mathbb K$-linear maps

$$
\boxed{D_i:Q_j\longrightarrow Q_{j+1}}
\tag{3}
$$

in every degree. They commute:

$$
D_iD_l=D_lD_i.
\tag{4}
$$

**Proof.** If $Nk=0$, differentiation gives

$$
N\partial_{a_i}k=-xF_i k,\qquad
N\partial_{b_i}k=-yF_i k,
$$

and therefore $N\mathscr D_i k=0$. Also $\mathscr D_i(xk)=x\mathscr D_i k$ and the analogous identity holds for $y$. Hence (2) preserves the denominator in (1).

For $f\in\mathbb K$,

$$
\mathscr D_i(fk)-f\mathscr D_i k
=(y\partial_{a_i}f-x\partial_{b_i}f)k
\in xK_j+yK_j.
$$

This proves coefficient-field linearity on the quotient. The raw differential operators (2) commute because the coefficient derivatives commute and do not act on $x,y$. Their induced operators therefore commute as well. $\square$

Thus $\bigoplus_jQ_j$ is a graded module for a commutative polynomial algebra of actual coefficient directions. This is additional structure on the minimal generators, not a claim that the actual pencil is a generic rectangular pencil.

If $F_\theta=0$ as an actual map, the corresponding induced operator is zero. One way to see this is to choose rational kernel bases independent of that redundant coefficient coordinate. The coefficient-field linearity in (3) then proves the assertion for every class. Hence the action factors through the actual multiplication-map space.

## Identification with the socle action

Let

$$
\mathcal C=\operatorname{coker}
[N:P\otimes S(-1)\to\overline T\otimes S].
$$

The elementary lifting argument from the preceding note works in every degree and gives

$$
\boxed{\operatorname{Soc}(\mathcal C)_j\cong Q_{j+1}}
\tag{5}
$$

with the fixed coordinates $x,y$. If $[t]$ is a socle class of degree $j$, choose $p_x,p_y\in P\otimes S_j$ with $Np_x=xt$, $Np_y=yt$. Its image is $[yp_x-xp_y]$. Different choices change this by $xK_j+yK_j$. Conversely, decompose a degree-$(j+1)$ kernel as $yp_x-xp_y$ and use coprimeness of $x,y$. This proves (5) without a splitting assumption for the pencil.

For $k\in K_j$, the actual coefficient response $F_i k$ defines a class in $\mathcal C_j$. The displayed differentiated equations show that both $xF_i k$ and $yF_i k$ are in $\operatorname{im}N$, so this class is in the socle. Taking $p_x=-\partial_{a_i}k$ and $p_y=-\partial_{b_i}k$ in (5) shows that its image is

$$
\boxed{[F_i k]\longleftrightarrow-D_i[k].}
\tag{6}
$$

If $k$ is multiplied by $x$ or $y$, the resulting coefficient response is zero in the next cokernel degree, because the old response was a socle class. This gives a second direct verification that (6) acts on minimal-generator spaces rather than all polynomial kernels.

For the actual directions represented by $A$ and $B$, the actions vanish. Indeed differentiation in $x,y$ gives

$$
Ak=-N\partial_xk,\qquad Bk=-N\partial_yk,
$$

so both corresponding classes in (6) are zero. Over the generic coefficient field, the commutative action therefore factors further through

$$
\mathcal A_{\mathbb K}/\operatorname{span}_{\mathbb K}(a,b),
\tag{7}
$$

as well as through any redundant actual coefficient directions.

The first corrected free map is precisely the degree-one part of this action: under (5),

$$
\widehat E_k(\tau)(v)\longleftrightarrow
-D_{(v\tau_g)_g}[k].
\tag{8}
$$

The rank-zero first-free branch is consequently the common kernel of all $D_\theta:Q_1\to Q_2$. In particular, a gap $Q_2=0$ makes this whole free test vanish. Commutativity alone does not remove a nonzero common-kernel class.

## Rank-one descent to a universal linear syzygy

There is a stronger conclusion when the generic linear-kernel space is one-dimensional.

**Theorem.** Assume $K_0=0$ and $\dim_{\mathbb K}K_1=1$. Then the following are equivalent:

* Every actual coefficient operator $D_\theta$ kills $Q_1$.
* There is a nonzero coefficient-linear map $L:\mathcal A\to P$, over the fixed base field, such that

$$
F_\theta L(\theta)=0\qquad\text{for every }\theta\in\mathcal A,
\tag{9}
$$

and the generic linear kernel is generated by

$$
\boxed{k(a,b;x,y)=xL(a)+yL(b).}
\tag{10}
$$

Thus $\nu_1=1$, $\nu_2=0$ implies existence of the particular actual universal syzygy (9). The conclusion is not that such a syzygy is impossible.

### Descent of the endpoint line

Choose a rational generator $k=xu+yv$ of $K_1$. If all operators vanish in $Q_2$, there are scalars $\alpha_i,\beta_i\in\mathbb K$ such that

$$
\mathscr D_i k=(\alpha_ix+\beta_iy)k.
$$

Comparing $x^2$ and $y^2$ gives

$$
-\partial_{b_i}u=\alpha_i u,\qquad
\partial_{a_i}v=\beta_i v.
\tag{11}
$$

Both endpoints are nonzero, since an endpoint equal to zero would give a common constant kernel. Equation (11) says that the projective line $[u]$ depends only on $a$, and $[v]$ only on $b$: in any affine projective chart, all derivatives of their coordinate ratios in the unwanted variables are zero. In characteristic zero, a rational function with those derivatives zero belongs to the corresponding smaller rational function field.

Interchanging $a,b$ and simultaneously $x,y$ preserves the one-dimensional generic kernel. Hence the two endpoint maps are the same rational map, say $\ell(a)\in\mathbb P(P)$. Scaling $a$ does not change this line, because it only rescales the pencil variable $x$. Choose a primitive homogeneous polynomial vector $u(a)$ of degree $d$ representing $\ell$; “primitive” means its coordinates have no nonconstant common factor. Here $d\ge1$, since a constant line would lie in the kernel of every actual coefficient map.

The line equation implies, for independent generic $a,b$,

$$
F_bu(a)=h(a,b)F_au(b)\ne0
\tag{12}
$$

for a rational scalar $h$. Nonvanishing follows from $K_0=0$. Swapping the parameters gives $h(a,b)h(b,a)=1$.

### Polynomial degree reduction

First suppose the generic rank of $\theta\mapsto F_\theta u(a)$ is at least two. For fixed generic $b$, the vector $F_au(b)$ is linear in $a$ and has at least two independent linear components. Its components therefore have greatest common divisor one over the field of rational functions in $b$. Equation (12) implies

$$
h(a,b)\in\mathbb C(b)[a],
\qquad \deg_a h=d-1.
$$

Likewise $h(a,b)^{-1}\in\mathbb C(a)[b]$. In reduced polynomial numerator and denominator, the first condition permits denominator factors only in $b$, and the second permits numerator factors only in $a$. The swapping identity consequently gives

$$
h(a,b)=\varepsilon\frac{f(a)}{f(b)},\qquad
\varepsilon\in\{1,-1\},\qquad \deg f=d-1.
\tag{13}
$$

Equation (12) now shows that $f(a)$ divides every coefficient of $F_bu(a)$ as a polynomial in $b$, hence divides every $F_i u(a)$. The combined constant map $p\mapsto(F_i p)_i$ is injective: its kernel is contained in the common kernel of a generic pair. A linear left inverse therefore shows that $f(a)$ divides every coordinate of $u(a)$. Primitivity forces $f$ constant and $d=1$.

The remaining action-rank-one case has the same conclusion. The lines $\operatorname{im}(\theta\mapsto F_\theta u(a))$ agree for generic $a,b$, by the nonzero cross relation (12). Call this common target line $\ell_T$, and let $U_0=\operatorname{span}\{u(a)}\subset P$. Every coefficient map sends $U_0$ into $\ell_T$. Common-column injection for one generic pair gives $\dim U_0\le2$. Dimension one would give a constant common kernel, so $\dim U_0=2$. Restriction to $U_0$ is a row of two independent linear functions of $a$. Its primitive kernel vector is linear, proving $d=1$ also in this case.

Thus $u(a)=L(a)$ for a coefficient-linear map. It satisfies (9). Polarizing (9) gives

$$
F_aL(b)+F_bL(a)=0,
\tag{14}
$$

so (10) is a nonzero generic pencil kernel and spans $K_1$. Conversely, (9)--(10) imply $\mathscr D_i k=0$ already before passage to the minimal-generator quotient. This proves the theorem.

The current [uniform evaluation floor](zero-free-rank.md) places the actual generic base in the action-rank-at-least-two case. The rank-one case was included to make the descent statement independent of that additional bound.

## Exact interaction with the second Cartan class

Assume the rank-one zero-first-free branch of the theorem. Choose the normalization (10), so $u_0=L(a)$, $u_1=L(b)$. Polarization (14) gives

$$
(F_\theta u_0,F_\theta u_1)
=-(A L(\theta),B L(\theta)).
\tag{15}
$$

The first compatibility equation may still have a nonzero constant obstruction. If it does, the line kernel does not extend. Suppose instead that this constant obstruction vanishes. Because the free obstruction is zero, the first correction exists for every omitted coefficient tuple $\tau$. In the conventions of [second-jet-compatibility.md](second-jet-compatibility.md), common-column injection and (15) give its exact free part:

$$
\boxed{\mathsf B^{\mathrm{lin}}_\tau(v)=L((v\tau_g)_g).}
\tag{16}
$$

The sign follows directly from the first target equation: the free coefficient derivative contributes $-(v\beta_0,v\beta_1)$ and the source derivative contributes $-(A\mathsf B,B\mathsf B)$, so $J\mathsf B=-\operatorname{ev}_H(v\tau)$. Equation (15) then gives (16).

The quadratic part in $\tau$ of the actual second obstruction is therefore

$$
\boxed{\Theta^{(2)}_\tau(k)
=\left[\sum_g\tau_gL_g((v\tau_h)_h)\right]
\in\mathcal C_1(R_0)_{4s-1},}
\tag{17}
$$

where $R_0=\Lambda W/(D,g_0\text{ for all }g)$. All other terms in the exact second-obstruction formula are at most linear in $\tau$.

The representative in (17) is automatically a vector-Cartan cycle:

$$
v\sum_g\tau_gL_g(v\tau)
=F_{v\tau}L(v\tau)=0\quad\text{in }(R_0)_{4s}.
\tag{18}
$$

Thus this quadratic term lands in the degree-one universal-vector homology of $R_0$ in exterior degree $4s-1$, inside the stated Cartan quotient. It is not proved to be zero or nonzero there.

On the same branch, every product $D_iD_j$ annihilates $Q_1$, since every $D_j$ already annihilates it. Consequently no nonvanishing conclusion for (17) follows from a binary class in $Q_3$. The actual first source lifts retained in (16) can still contribute to the distinct $W$-Cartan class (17). Identifying these two targets without an additional map would erase precisely that information.

## Remaining actual exclusion

The new minimal-index implication is precise: when the generic line kernel has dimension one, absence of a quadratic free response forces a coefficient-linear map $L$ satisfying the actual quadratic identity (9), after the same base quotient. Equivalently, its polarized tensor is alternating as in (14).

No classification excluding that tensor for this four-slot multiplication family has been proved here. The inherited classification of self-adjoint degree-one endomorphisms concerns a different full principal-kernel module; it cannot be transferred without identifying the current quotient, coefficient space, and pairings. A valid exclusion of (9) would force a nonzero first free response whenever $\nu_1=1$. Otherwise the constant first compatibility and the actual Cartan class (17) remain the explicit extension tests.

The ordinary exterior Koszul construction supplies no automatic nonzero $L$ in these degrees. A source component $g$ formed by multiplying a coefficient component $h$ would require an exterior multiplier of degree

$$
r_g-(d_h-1)=4s+2-d_g-d_h.
$$

This is nonnegative only for $(g,h)=(a,a)$, when it is zero. That coefficient has even degree $2s$, so the repeated-slot antisymmetric Koszul row is zero, while its scalar identity row would require $a_f^2=0$ in the actual base quotient. The latter does not hold generically, since squares of even $2s$-forms span the nonzero top target by polarization. Any nontrivial universal syzygy must therefore use additional contraction or endomorphism structure, or the actual quotient relations.

For higher-dimensional $Q_1$, the commuting action (3)--(8) remains valid, but the rank-one descent proof does not apply: vanishing in $Q_2$ can mix different linear generators. No minimal-index gap, universal RC theorem, or generic absence of $K_1$ is claimed.
