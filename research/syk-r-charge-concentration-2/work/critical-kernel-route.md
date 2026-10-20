# Critical kernel: a local resolvent identity and a dimension barrier

Date: 2026-10-20. Status: direct exploratory derivation; not independently reviewed. The unit's `ENTRY.md` was read in full. This note supplies no new RC parameter and no upper bound for the actual critical exterior kernel.

## Target

For odd $q$, put $A=\Lambda^q\mathbb C^{3q}$ and $\tau(a,b,c)=\operatorname{top}(abc)$. At a generic coefficient $\beta$, let $K=\ker(\beta:A\to A^*)$, let $U=A/K$, and define the actual operators by

$$
\beta S_a[x]=ax,\qquad a\in K.
$$

Write $k=\dim K$ and $d=k-1=\dim H_\beta^q$. The accepted upstream result gives $K K=0$, commuting symplectic self-adjoint $S_a$, and, on a full coefficient open,

$$
\{a\in K:S_a^2=0\}=\{0\}.
$$

These statements are used at their recorded evidence status. The [balanced-tensor proof](https://github.com/chimingchang/syk-r-concentration/blob/f429890f86e15b07b2a4dec3ac01ee1cbb96920c/research/rc-universal-acacia-20261013/work/universal-structure/critical-balanced-tensor-excludes-square-zero-incidence.md) expressly does not assert closure of $S(K)$ under multiplication. The [nilspace continuation](https://github.com/chimingchang/syk-r-concentration/blob/f429890f86e15b07b2a4dec3ac01ee1cbb96920c/research/rc-universal-acacia-20261013/work/universal-structure/critical-balanced-nilspace-strict-rank-and-leaf-barrier.md) proves only a general-point nilspace rank inequality and explains why a change of base along a kernel leaf preserves all nilpotent power ranks.

The current unit's new wall allowance is $560$ at $q=11$. In the contact reduction it would suffice to construct a critical coefficient and an endpoint parameter with $2d+e\le560$, where $e$ is the endpoint-pairing corank. An upper bound for $d$, together with an endpoint estimate, remains necessary.

## Exact local identity

The following calculation applies to any alternating three-tensor with a regular contraction, and therefore retains the actual exterior coefficient structure.

Choose a linear complement, still denoted $U$, so that $A=K\oplus U$. Define the nondegenerate alternating form

$$
\Omega(x,y)=\tau(\beta,x,y),\qquad x,y\in U.
$$

Represent the actual quotient operators on this complement by

$$
\Omega(S_a x,y)=\tau(a,x,y).
$$

For $u\in U$, define $T_u\in\operatorname{End}(U)$ by

$$
\Omega(T_u x,y)=\tau(u,x,y).
$$

In particular $T_u$ depends linearly on $u$, is symplectic self-adjoint, and satisfies $T_u u=0$. For $v\in K$, set

$$
D(u,v)=I+S_v+T_u.
$$

At $(u,v)=(0,0)$ this is invertible. At every nearby regular coefficient $\beta+u+v$, projection of its kernel onto $K$ is an isomorphism. Thus for each $a\in K$ its unique kernel vector with fixed $K$-coordinate $a$ has the form $a+x_a(u,v)$ with $x_a(u,v)\in U$.

The contraction equation against $y\in U$ is

$$
0=\tau(\beta+u+v,a+x_a,y)
 =\Omega(D(u,v)x_a-S_a u,y).
$$

Here $\tau(K,K,A)=0$ removes the terms with two $K$ arguments. Consequently the graph is exactly

$$
x_a(u,v)=D(u,v)^{-1}S_a u.
\tag{1}
$$

Its equation against $b\in K$ gives the additional identity

$$
\boxed{\;
\Omega\!\left(S_bu,\,(I+S_v+T_u)^{-1}S_a u\right)=0
\quad(a,b,v\in K,\ u\in U).
\;}
\tag{2}
$$

The identity is rational on the invertibility chart, and holds identically there. Its proof uses the whole moving kernel, rather than interpreting a derivative of a moving pencil as a product inside the original pencil.

Taking $v=0$, replacing $u$ by $tu$, and comparing coefficients gives the hierarchy

$$
\Omega(S_bu,T_u^j S_a u)=0
\qquad(j\ge0).
\tag{3}
$$

The $j=0$ identity is the established commutation relation. At $j=1$, self-adjointness of $T_u$ gives the cubic condition

$$
\boxed{\;\tau(u,S_a u,S_b u)=0.\;}
\tag{4}
$$

All products and operators in (1)–(4) come from the same three-tensor. These formulas do not assert that $S_aS_b$ is physical.

## Conditional spectral support

Suppose additionally that the commuting pencil is simultaneously diagonalizable. Write

$$
U=\bigoplus_{\chi}U_\chi,\qquad
S_a|_{U_\chi}=\chi(a)I.
$$

Since $S_\beta=I$, every joint character satisfies $\chi(\beta)=1$. Self-adjointness makes distinct character spaces $\Omega$-orthogonal, and each $U_\chi$ is symplectic.

Take $x\in U_\chi$, $y\in U_\psi$, and $z\in U_\eta$. Polarizing (4) at $u=x+y+z$ gives

$$
\tau(x,y,z)
\det\begin{pmatrix}
1&1&1\\
\chi(a)&\psi(a)&\eta(a)\\
\chi(b)&\psi(b)&\eta(b)
\end{pmatrix}=0
\qquad(a,b\in K).
\tag{5}
$$

Thus a nonzero coefficient $\tau(x,y,z)$ requires $\chi,\psi,\eta$ to be affinely collinear in the hyperplane $\chi(\beta)=1$. This condition includes coinciding characters. It is a support restriction, not a statement that the characters all lie on one line.

Equation (5) is only conditional on simultaneous diagonalizability. Vanishing of the nilspace $\{a:S_a\text{ is nilpotent}\}$ would not by itself prove simultaneous diagonalizability: a pencil can have injective joint-character map while its operators retain nonzero Jordan parts.

## Sharp abstract bound

The following coefficient count and example were supplied by the `balanced_nil` exploration branch.

Suppose an alternating three-tensor on an $M$-dimensional Hermitian space has contraction Gram $cI$, with $c>0$, and $\tau(K,K,A)=0$. Use an orthogonal splitting $A=K\oplus U$. The only supported coefficient types are $KUU$ and $UUU$. Counting a coefficient once for each slot belonging to the indicated subspace gives

$$
c\dim K=\|\tau_{KUU}\|^2,\qquad
c\dim U=2\|\tau_{KUU}\|^2+3\|\tau_{UUU}\|^2.
$$

Hence

$$
c(M-3\dim K)=3\|\tau_{UUU}\|^2\ge0,\qquad
\dim K\le\frac M3.
\tag{6}
$$

Even square-zero exclusion, nilspace vanishing, and multiplication closure together cannot improve this abstract bound. For $M=3s$, take

$$
A=\bigoplus_{i=1}^s\mathbb C_i^3,\qquad
\tau=\sum_{i=1}^s\operatorname{vol}_i.
$$

The contraction Gram is $I$. For generic $\beta=(\beta_i)$, every $\beta_i$ is nonzero and

$$
K_\beta=\bigoplus_i\mathbb C\beta_i,\qquad \dim K_\beta=s.
$$

Writing $a_i=t_i\beta_i$, the operator $S_a$ is $t_iI$ on the $i$th two-dimensional quotient block. The pencil is a closed semisimple algebra and has no nonzero nilpotent or square-zero member. At the exact exterior ambient dimension,

$$
s=\frac13\binom{3q}{q}=\binom{3q-1}{q-1}.
$$

Thus the best possible general bound using these abstract hypotheses is exponential in $q$.

This direct-sum example is reducible. The next family shows that adding irreducible connected symmetry and a scalar centroid still does not produce a small absolute bound.

## Balanced Cartan tensor with a large regular kernel

There is a direct family showing that balance, irreducible connected symmetry, scalar centroid, and even complete diagonalizability do not bound the kernel by a small absolute number. It also satisfies the entire local identity above.

Let $m\ge3$, take $A=\mathfrak{sl}_m(\mathbb C)$, and put

$$
\tau(X,Y,Z)=\operatorname{tr}(X[Y,Z]).
\tag{7}
$$

This is an alternating three-tensor. With the Hilbert–Schmidt Hermitian form and an orthonormal traceless Hermitian basis $H_i$, its contraction Gram is

$$
G_{i\ell}
=\sum_{j<k}\tau(H_i,H_j,H_k)
 \overline{\tau(H_\ell,H_j,H_k)}
=m\delta_{i\ell}.
\tag{8}
$$

For completeness, the completeness identity for this basis is

$$
\sum_i H_i X H_i=\operatorname{tr}(X)I-\frac1mX,\qquad
\sum_i H_i^2=\frac{m^2-1}{m}I.
$$

For traceless $X$ these imply

$$
\sum_i[H_i,[H_i,X]]=2mX.
$$

Pairing with $X$ and polarizing gives the ordered contraction Gram $2mI$; passing from ordered pairs to $j<k$ gives (8). Hence the tensor has exactly the positive scalar balance required by the square-zero exclusion mechanism.

Choose $\beta=\operatorname{diag}(\beta_1,\ldots,\beta_m)$ with distinct diagonal entries and trace zero. Then

$$
K_\beta=\{a:[\beta,a]=0\}
       =\{\text{traceless diagonal matrices}\},
\qquad
\dim K_\beta=m-1.
\tag{9}
$$

The kernel is abelian, so its literal tensor products vanish. On the quotient, represented by off-diagonal matrix units, the actual operators are

$$
S_a E_{ij}
 =\frac{a_i-a_j}{\beta_i-\beta_j}E_{ij}.
\tag{10}
$$

They commute, are symplectic self-adjoint, and are simultaneously diagonalizable. Moreover

$$
S_a^2=0\ \Longleftrightarrow\
S_a\text{ is nilpotent}\ \Longleftrightarrow\
a=0.
\tag{11}
$$

The conjugation action of $SL_m$ is connected and irreducible on $A$ and preserves $\tau$. Its tensor centroid consists only of scalars. Here the centroid means the operators that can be moved freely among the three tensor slots. For any nondegenerate three-tensor these operators commute: moving $R$ and $S$ through different slots gives

$$
\tau(RSx,y,z)
=\tau(Sx,Ry,z)
=\tau(x,Ry,Sz)
=\tau(Rx,y,Sz)
=\tau(SRx,y,z).
$$

They therefore form a finite-dimensional commutative algebra. Its nilradical has a nonzero common annihilator in $A$, invariant under every tensor automorphism because the nilradical is characteristic. Irreducibility forces that annihilator to be all of $A$, so the nilradical is zero. The centroid is consequently a product of copies of $\mathbb C$. The connected symmetry group fixes its finitely many primitive idempotents; their images would be invariant subspaces. Irreducibility leaves only the identity idempotent, proving scalarity.

The physical pencil is nevertheless generally not closed under products. Already in $\mathfrak{sl}_3$, choose

$$
\beta=\operatorname{diag}(-1,0,1),\qquad
a=\operatorname{diag}(1,-2,1).
$$

The $S_a$ eigenvalues on $E_{12},E_{23},E_{13}$ are respectively $-3,3,0$. If $S_a^2=S_b$ for diagonal $b$, (10) would imply

$$
b_1-b_2=-9,\qquad
b_2-b_3=-9,\qquad
b_1-b_3=0,
$$

which is impossible.

Thus the stated balanced regular-kernel properties permit

$$
\dim K=m-1=\sqrt{\dim A+1}-1
$$

with no generic nilspace at all. This is not an exterior-algebra counterexample or an RC counterexample. It shows why proving semisimplicity from balance, even if possible, would leave a separate kernel-dimension problem. The physical dimension $3q$ and the exterior multiplication geometry must enter any bound small enough for the present wall target.

## Consequence for this route

The exact local graph (1), its rational identity (2), and the cubic spectral restriction (5) give concrete constraints beyond an isolated commuting pencil. They do not presently control $d$, the endpoint corank, or the simultaneous presence of physical generalized eigenspaces.

The Cartan family already meets the strongest semisimple version of these constraints with unbounded $k$. A useful continuation would therefore have to exploit a property specific to $\tau=\operatorname{top}(abc)$ on $\Lambda^q\mathbb C^{3q}$, or an actual small-corank coefficient. Repeating the square-zero exclusion, adjoining powers to the physical pencil, or merely establishing nilspace vanishing would not finish the required contact witness.
