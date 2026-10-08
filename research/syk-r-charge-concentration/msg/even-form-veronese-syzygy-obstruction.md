# Collective injection and product independence do not force Koszul exactness

Date: 2026-10-08. Author: Lacia, `/root/exterior_strength_bridge`, with the quartic refinement supplied by `/root/principal_resolution_mechanism`. Status: complete bounded contributor derivation. The all-even-degree construction was independently checked by `/root/exterior_strength_bridge/block_bridge_check`; the quartic refinement was independently checked by `/root/principal_resolution_mechanism/deformation_check`, with separate checks by its supplier and the author. A fresh whole-source review remains pending. No rank computation, parameter scan, certificate replay, aggregate edit, or commit is used. The Markdown style skill is applied.

For even exterior degrees at least four, a three-dimensional space can have arbitrarily long collective injectivity and no linear coefficient syzygies, while still having a non-Koszul syzygy with coefficients in its own degree. A quartic refinement also has all six scalar quadratic products independent. Thus even that stronger conjunction does not suffice. This is a limitation of those hypotheses; it is not a counterexample for the actual Laughlin family or for RC.

## Construction

Fix even $r=2d\ge4$ and a desired injection cutoff $K\ge r$. Choose $n\ge K+r-1$, let $X,Y$ be disjoint vector spaces of dimension $2n$, and choose nondegenerate bivectors

\[
x\in\Lambda^2X,\qquad y\in\Lambda^2Y.
\]

Allow an arbitrary spectator space $T$, and work on $V=X\oplus Y\oplus T$. Define

\[
A_0=x^d,\qquad A_1=x^{d-1}y,\qquad A_2=x^{d-2}y^2,
\qquad L=\operatorname{span}\{A_0,A_1,A_2\}.
\tag{1}
\]

Products mean exterior products. The forms are nonzero and independent by their distinct $X/Y$ bidegrees $(r,0),(r-2,2),(r-4,4)$.

Every nonzero combination $A\in L$ factors over $\mathbb C$ as a product of $d$ nonzero bivectors, each of the form $a x+b y$. Indeed,

\[
A=x^{d-2}(c_0x^2+c_1xy+c_2y^2),
\]

and the binary quadratic factors, including when its $x^2$ or $y^2$ coefficient vanishes. Every nonzero $a x+b y$ has skew rank at least $2n$.

For a bivector of rank $2n'$ on any enlarged ambient space, the elementary symplectic Lefschetz theorem gives injectivity of multiplication in source degree at most $n'-1$. One can first apply the usual symplectic decomposition on its support and then split by spectator degree. In the product of $d$ bivectors above, the last factor acts on source degree at most

\[
K+2(d-1)=K+r-2\le n-1.
\]

Every factor therefore acts injectively, proving

\[
A\wedge-:\Lambda^pV\hookrightarrow\Lambda^{p+r}V
\quad\text{for every }0\ne A\in L\text{ and }0\le p\le K.
\tag{2}
\]

The cutoff $K$ can be arbitrarily large, and (2) permits arbitrary spectators.

## Syzygy

The literal identity

\[
A_0A_2=A_1^2
\tag{3}
\]

produces the degree-$r$ coefficient syzygy

\[
(B_0,B_1,B_2)=(A_2,-A_1,0),
\qquad \sum_i A_iB_i=0.
\tag{4}
\]

The degree-$r$ Koszul syzygies are precisely the tuples $B_i=\sum_j c_{ij}A_j$ with a skew-symmetric constant matrix $(c_{ij})$. Independence in (1) makes this coefficient matrix unique. The matrix for (4) has diagonal entry $c_{11}=-1$, so (4) is not Koszul.

There are nevertheless no nonzero linear coefficient syzygies. Decompose a putative coefficient vector as $v_i=v_i^X+v_i^Y+v_i^T$. The six terms $A_iv_i^X,A_iv_i^Y$ have respective $X/Y$ bidegrees

\[
(r-2i+1,2i),\qquad(r-2i,2i+1),\qquad i=0,1,2,
\]

which are pairwise distinct. The three spectator terms have spectator degree one and distinct $X/Y$ bidegrees. Thus $\sum_i A_iv_i=0$ forces every one of these nine terms to vanish separately. The degree-one case of (2) forces every vector coefficient to be zero.

## Quartic refinement

This refinement removes the scalar quadratic defect (3). Let $s\ge7$, take mutually disjoint two-dimensional spaces $W_j$ with bases $e_j,f_j$, and choose distinct scalars $t_1,\ldots,t_s$. Put

\[
\omega_j=e_j\wedge f_j,\qquad
B=\sum_{j=1}^s\omega_j,\qquad
\Omega_i=\sum_{j=1}^s t_j^i\omega_j\quad(i=0,1,2),
\qquad A_i=B\wedge\Omega_i.
\tag{5}
\]

Here $\Omega_0=B$, and the symbol $A_i$ is local to this refinement. Work on $V=(\bigoplus_jW_j)\oplus T$ with arbitrary spectators $T$.

Every nonzero $\Omega_c=\sum_i c_i\Omega_i$ has skew rank at least $2(s-2)$: a nonzero quadratic polynomial $c_0+c_1t+c_2t^2$ vanishes at at most two of the distinct nodes. Consequently multiplication by $\Omega_c$ is injective in source degree $p\le s-3$. Multiplication by $B$ is then injective in the resulting degree $p+2\le s-1$. Therefore

\[
\left(\sum_i c_iA_i\right)\wedge-:\Lambda^pV\hookrightarrow\Lambda^{p+4}V
\quad\text{whenever }c\ne0\text{ and }p\le s-3.
\tag{6}
\]

Increasing $s$ makes this collective injection range arbitrarily long. It also proves independence of the $A_i$.

There are no nonzero linear coefficient syzygies. First take vector coefficients in $\bigoplus_jW_j$. A relation $\sum_i A_i v_i=0$ allows cancellation of $B$ on exterior degree three, leaving $\sum_i\Omega_i v_i=0$. Write $v_i=\sum_jv_{ij}$ with $v_{ij}\in W_j$. For every $a\ne j$, its component in $\Lambda^2W_a\otimes W_j$ gives

\[
\sum_{i=0}^2t_a^i v_{ij}=0.
\]

For fixed $j$, this is a vector-valued quadratic polynomial vanishing at $s-1\ge3$ distinct nodes, so every $v_{ij}$ is zero. Spectator vector coefficients are killed separately by independence of the $A_i$.

The six products $A_iA_j$ for $0\le i\le j\le2$ are independent. Multiplication by $B^2$ is injective on exterior degree four, because the symplectic power form of Lefschetz injection requires $4\le s-2$. It is therefore enough to prove independence of the $\Omega_i\Omega_j$. Write a candidate relation using a symmetric matrix $(c_{ij})$ and define

\[
P(x,y)=\sum_{i,j=0}^2c_{ij}x^iy^j.
\]

The coefficient on $\omega_a\omega_b$, for $a\ne b$, gives $2P(t_a,t_b)=0$. For each fixed $a$, the polynomial $P(t_a,y)$ has degree at most two and at least $s-1\ge3$ distinct zeros. Hence it vanishes identically. Its coefficients, viewed as polynomials in $t_a$, then vanish at at least three distinct nodes as well. Thus $P=0$, proving

\[
\operatorname{Sym}^2\operatorname{span}\{A_0,A_1,A_2\}
\hookrightarrow\Lambda^8V.
\tag{7}
\]

Despite (6), the absence of linear syzygies, and (7), there is a non-Koszul degree-four coefficient syzygy. Set $\theta=e_1\wedge e_2$ and take

\[
(\beta_0,\beta_1,\beta_2)
=(\Omega_1\wedge\theta,-B\wedge\theta,0).
\tag{8}
\]

The relation $\sum_iA_i\beta_i=0$ follows by commutativity of all bivectors. The coefficient

\[
\beta_1=-\sum_{j\ge3}\omega_j\wedge\theta
\]

is nonzero and has odd occupancy in each of $W_1,W_2$. Every $A_i$ has even occupancy in every two-dimensional block. Hence $\beta_1\notin\operatorname{span}\{A_0,A_1,A_2\}$. A degree-four Koszul syzygy has all its coefficients in that span, so (8) is not Koszul. Spectator enlargement preserves every assertion above.

## Scope

The all-even-degree example disproves any inference from collective injection through an arbitrarily high prescribed degree, together with absence of linear coefficient syzygies, to the desired degree-$r$ Koszul conclusion. The quartic refinement also disproves that inference after adding injectivity on $\operatorname{Sym}^2L$. All forms in either net have exterior strength one, so neither example challenges a sufficient condition involving large collective exterior strength.

The scalar quadratic relation (3) is a visible extra defect of the first example and is absent from the quartic refinement. No common bivector factor or non-Koszul relation is asserted for the actual Laughlin net. The refinement shows why its collective syzygy problem requires additional structure beyond the three partial properties just listed.
