# Endpoint cone after breaking double-star symmetry

Date: 2026-10-20. Author: Lacia research team.

Status: an exact quotient reduction, a decisive obstruction for every coefficient with a linear factor, and an absolute conditional bound for the mixed pencil. No coefficient satisfying the wall target is established. The cone calculation has been checked independently within the research team; no separate external mathematical review has been obtained.

## Result

The perturbation \(\delta=\omega^4v/24\) in the [symmetry-breaking construction](symmetry-breaking-route.md) lifts all 180 previously known endpoint isolates. Nevertheless, taking \(\theta=\delta\) cannot approach the desired endpoint corank. For every degree-eleven \(\beta\) on a 33-dimensional space, every degree-nine coefficient with a linear factor satisfies

\[
\theta=vD
\quad\Longrightarrow\quad
\operatorname{corank}N_\theta\ge64\,512\,239.
\tag{1}
\]

This is a bound on the actual cohomology quotient, without a critical injection assumption. The raw central corank of \(\beta+xy\theta\) is at least \(64\,512\,240\), far above the target 595. The earlier 180-dimensional radical for pure \(\delta\) is valid but much weaker.

For a genuinely mixed coefficient \(\theta=\theta_H+t\delta\), the one-variable cone gives an exact formula

\[
e=\operatorname{corank}N_\theta
=k+\operatorname{corank}G_\theta.
\tag{2}
\]

Here \(k\) is the kernel dimension of a fixed cross-pairing, and \(G_\theta=G_0+tB_\delta\) is a symmetric pencil on an explicitly defined quotient \(E_0\). The perturbation cannot alter \(k\). If \(Z\) is the radical of \(B_\delta\) on \(E_0\), then

\[
e_{\mathrm{generic}}
\le k+\operatorname{corank}(G_0|_Z).
\tag{3}
\]

All spaces and maps below retain the incoming \(\beta W\) boundaries and the actual shared exterior coefficients. In particular, this reduction does not replace them by independently selectable matrix entries.

## Linear-factor obstruction

There is a general statement for odd \(q\ge3\). Let \(\dim W=3q\), let \(\beta\in\Lambda^qW\), and suppose \(\theta\in\Lambda^{q-2}W\) has a nonzero linear factor \(v\). Choose

\[
W=Q\oplus\mathbb Cv,\qquad
\beta=b+va,\qquad
\theta=vD,
\]

where \(\dim Q=3q-1\), \(\deg b=q\), \(\deg a=q-1\), and \(\deg D=q-3\). Put \(B=\beta+xy\theta\) on \(W\oplus\mathbb Cx\oplus\mathbb Cy\).

Every \(u\in\ker(b:\Lambda^qQ\to\Lambda^{2q}Q)\) gives a literal central kernel vector \(vu\in\Lambda^{q+1}W\), because \(Bvu=0\). Consequently

\[
\begin{aligned}
\operatorname{corank}\!\left(
B:\Lambda^{q+1}\to\Lambda^{2q+1}
\right)
&\ge \binom{3q-1}{q}-\binom{3q-1}{2q}\\
&=\binom{3q-1}{q-1}.
\end{aligned}
\tag{4}
\]

This argument concerns the raw map and has no quotient or injectivity proviso.

For the stronger quotient statement, write \(H_b^j\) for the cohomology of multiplication by \(b\) on \(\Lambda Q\). The vertical subquotient of \(H_\beta^{q+1}\) is

\[
V=H_b^q/(aH_b^1).
\tag{5}
\]

It lies in the radical of \(N_{vD}\). Suppose first that \(b\ne0\), and put

\[
C=\binom{3q-1}{q-1},\qquad
h=\dim H_b^{q-1},\qquad
r=\dim H_b^1.
\]

Exterior duality gives \(\operatorname{rank}b_q=\operatorname{rank}b_{q-1}\). Since \(b_0\) has rank one and \(\binom{3q-1}{q}=2C\),

\[
\dim H_b^q=C+h-1.
\tag{6}
\]

The annihilator \(K=\{u\in Q:bu=0\}=H_b^1\) has dimension \(r\le q\): choosing a basis of \(K\), the equation \(bu=0\) for each basis vector forces \(b\) to contain their exterior product. Choose a nonzero decomposable \((q-2)\)-form \(\xi\) in a complement of \(K\). The map \(u\mapsto u\xi\) injects \(K\) into \(\ker b_{q-1}=H_b^{q-1}\). Hence \(h\ge r\), and

\[
\dim V
=C+h-1-\operatorname{rank}(a:H_b^1\to H_b^q)
\ge C-1.
\tag{7}
\]

If \(b=0\), then \(\dim V\ge2C-(3q-1)\ge C-1\) for \(q\ge3\). Thus, uniformly,

\[
\boxed{\operatorname{corank}N_{vD}
\ge\binom{3q-1}{q-1}-1.}
\tag{8}
\]

At \(q=11\), \(C=\binom{32}{10}=64\,512\,240\), proving (1). The case \(b=0\) actually gives \(\dim V\ge129\,024\,448\).

The obstruction applies to any linear factor, including one that depends on \(t\). In particular,

\[
\theta_H=z\omega^4/24
\quad\Longrightarrow\quad
\theta_H+t\delta=(z+tv)\omega^4/24
\]

still has a linear factor and is excluded. A useful full invariant starting coefficient must escape this factorization after the perturbation.

## Exact endpoint quotient

Return to \(q=11\). Choose the complement \(Q\) to the particular vector \(v\) used in \(\delta\), and decompose the actual coefficients as

\[
\beta=b+va,\qquad
\theta=\eta+vD,
\]

with degrees

\[
\deg(b,a,\eta,D)=(11,10,9,8),\qquad \dim Q=32.
\]

These components are obtained from the chosen \(\beta,\theta\); they are not new independent parameter spaces. Fix the volume convention \(\operatorname{top}_W(vu)=\operatorname{top}_Q(u)\).

A degree-twelve vector is \(x+vy\), where \(\deg x=12\) and \(\deg y=11\). It is a \(\beta\)-cycle exactly when

\[
bx=0,\qquad ax=by.
\tag{9}
\]

The incoming boundaries are exactly

\[
\beta(u+vc)=bu+v(au-bc),
\qquad u\in Q,\quad c\in\mathbb C.
\tag{10}
\]

It follows that there is an exact sequence

\[
0\longrightarrow
V:=H_b^{11}/aH_b^1
\longrightarrow H_\beta^{12}
\longrightarrow
E:=\ker(a:H_b^{12}\to H_b^{22})
\longrightarrow0.
\tag{11}
\]

For example, a class with zero projection in \(H_b^{12}\) can be reduced by (10) to \(vy\), with \(by=0\). Its remaining identifications are \(y\mapsto y-bc\) and \(y\mapsto y+au\) for \(bu=0\), giving exactly \(V\).

The induced symmetric pairing on two lifts is

\[
N_\theta(x+vy,x'+vy')
=\operatorname{top}_Q
\left[Dxx'-\eta(yx'+xy')\right].
\tag{12}
\]

In particular, \(V\) is isotropic. Its cross-pairing with \(E\) is, up to an overall sign,

\[
T_\eta:V\longrightarrow H_b^{20}/aH_b^{10}=E^*,
\qquad [y]\longmapsto[\eta y].
\tag{13}
\]

The equality with \(E^*\) follows from the nondegenerate exterior-duality pairing on \(b\)-cohomology. The map is well defined on \(V\), because \(\eta(aH_b^1)\subset aH_b^{10}\).

Set

\[
k=\dim\ker T_\eta,\qquad
E_0=
\ker(a:H_b^{12}\to H_b^{22})
\cap
\ker(\eta:H_b^{12}\to H_b^{21}).
\tag{14}
\]

Thus \(E_0\) is the annihilator of the cross-pairing. Splitting off the nondegenerate pairing between complements of \(\ker T_\eta\) and \(E_0\) leaves

\[
\operatorname{corank}N_\theta
=k+\operatorname{corank}(N_\theta|_{E_0}).
\tag{15}
\]

The last restriction means the pairing on arbitrary cycle lifts of \(E_0\). It is independent of those lifts. There is no additional Schur correction: the vertical block is zero, and the cross-pairing vanishes on \(E_0\).

More explicitly, in complements adapted to (14), the nonzero part of the matrix has the form

\[
\begin{pmatrix}
0&K&0\\
K^{\mathsf T}&G_{11}&G_{10}\\
0&G_{01}&G_{00}
\end{pmatrix},
\tag{16}
\]

where \(K\) is invertible. Adding vertical vectors to the last two blocks removes \(G_{11},G_{10},G_{01}\) while leaving \(G_{00}\) unchanged. The omitted vertical kernel has dimension \(k\).

## Canonical reduced map

For \([x]\in E_0\), choose representatives \(x,y,z\) satisfying

\[
bx=0,\qquad ax=by,\qquad \eta x=bz,
\qquad \deg z=10.
\tag{17}
\]

Then

\[
c=Dx-\eta y-az
\tag{18}
\]

is a \(b\)-cycle of degree twenty. It defines a canonical symmetric map

\[
\Phi_\theta:E_0\longrightarrow
\frac{H_b^{20}}{aH_b^{10}+\eta H_b^{11}}
=E_0^*,
\qquad [x]\longmapsto[c].
\tag{19}
\]

Here are all representative checks:

* Changing \(y\) by a \(b\)-cycle changes \(c\) by an element of \(\eta H_b^{11}\).
* Changing \(z\) by a \(b\)-cycle changes \(c\) by an element of \(aH_b^{10}\).
* Replacing \(x\) by \(x+bu\), with \(u\in Q\), permits \(y\mapsto y+au\) and \(z\mapsto z-\eta u\). Then \(c\mapsto c+bDu\), a genuine \(b\)-boundary.

The condition \(bc=0\) follows from \(by=ax\), \(bz=\eta x\), and \(b\eta=-\eta b\). Pairing (18) with \(x'\) gives

\[
\begin{aligned}
G_\theta(x,x')
&=\operatorname{top}_Q
\left[Dxx'-\eta(yx'+xy')\right]\\
&=\operatorname{top}_Q
\left[Dxx'-a(xz'+x'z)\right].
\end{aligned}
\tag{20}
\]

This proves the exact formula

\[
\boxed{e=k+\dim\ker\Phi_\theta.}
\tag{21}
\]

For pure \(\theta=vD\), one has \(\eta=0\), \(k=\dim V\), and \(E_0=E\). Thus

\[
e=\dim V+\operatorname{corank}
\left(\operatorname{top}_Q(Dxx')\big|_E\right),
\tag{22}
\]

which also proves that the vertical bound in (8) is a bound on the actual endpoint radical.

## Absolute conditional bound for the pencil

Choose a symplectic partner \(w\) of \(v\) in the original 32-dimensional \(U\). With \(S\) its 30-dimensional symplectic complement and \(z\) the original extra coordinate, write

\[
U=\mathbb Cv\oplus\mathbb Cw\oplus S,\qquad
\omega=vw+\Omega,\qquad
Q=S\oplus T,\quad T=\operatorname{span}(w,z).
\tag{23}
\]

Then \(\delta=v\Omega^4/24\). If the actual starting coefficient decomposes as \(\theta_H=\eta+vD_0\), the pencil has

\[
D=D_0+t\Omega^4/24.
\tag{24}
\]

In particular, \(V,E,E_0,T_\eta\), and \(k\) remain fixed as \(t\) varies. On \(E_0\),

\[
G_\theta=G_0+tB_\delta,\qquad
B_\delta(x,x')=\operatorname{top}_Q(\Omega^4xx'/24).
\tag{25}
\]

Let \(Z=\operatorname{rad}(B_\delta|_{E_0})\). A complement \(Y\) of \(Z\) has a nondegenerate \(B_\delta\)-restriction. Choose \(Z_1\subset Z\) on which \(G_0\) has nondegenerate restriction of size \(\operatorname{rank}(G_0|_Z)\). The determinant on \(Y\oplus Z_1\) has leading coefficient

\[
t^{\dim Y}\det(B_\delta|_Y)\det(G_0|_{Z_1})\ne0.
\tag{26}
\]

Therefore, outside a finite set of values of \(t\),

\[
\boxed{e\le k+\operatorname{corank}(G_0|_Z).}
\tag{27}
\]

This is an absolute conditional upper bound, rather than a rank gain relative to an unknown baseline. It is useful only after controlling both quantities on the right. For instance, \(k=0\) and nondegeneracy of \(G_0|_Z\) imply a generically nondegenerate endpoint pairing. No such instance is proved here.

Under the critical injection hypothesis, the established sufficient wall condition is \(2d+e\le560\), with \(d=\dim H_\beta^{11}\). Thus a concrete sufficient criterion for this pencil is

\[
2d+k+\operatorname{corank}(G_0|_Z)\le560.
\tag{28}
\]

In the full \(H\)-invariant \(\beta\) family, the already proved bound \(d\ge181\) leaves at most 198 dimensions for the last two terms when \(d=181\).

## Primitive form of the remaining radical

Put \(L=\Omega\wedge-\). The decomposition by spectator degree gives

\[
\Lambda^{12}Q
=\Lambda^{12}S
\oplus T\otimes\Lambda^{11}S
\oplus\Lambda^2T\otimes\Lambda^{10}S,
\]

and the corresponding decomposition of \(\Lambda^{20}Q\). On these three summands, \(L^4\) is respectively surjective, bijective, and injective. More precisely,

\[
\ker(L^4:\Lambda^{12}Q\to\Lambda^{20}Q)
=P^{12}(S),
\]

\[
\operatorname{coker}L^4
\simeq\Lambda^2T\otimes L^3P^{12}(S).
\tag{29}
\]

Here \(P^{12}(S)=\ker(L^4:\Lambda^{12}S\to\Lambda^{20}S)\) is the primitive degree-twelve space. Both spaces in (29) have dimension

\[
\binom{30}{12}-\binom{30}{10}=56\,448\,210.
\tag{30}
\]

For completeness, the primitive decomposition \(\Lambda^jS=\bigoplus_iL^iP^{j-2i}(S)\) proves these assertions directly. A primitive degree-\(r\) vector has the nonzero string \(p,Lp,\ldots,L^{15-r}p\). In degree twelve, only the \(P^{12}\) string is killed by four additional powers; in degree eleven the map reaches the dual degree nineteen bijectively; in degree ten all strings survive, and the missing degree-eighteen string is \(L^3P^{12}\).

Let \(\pi\) be the projection onto the cokernel in (29), and let \(J\) denote the inverse of \(L^4\) on the complementary primitive strings. Then

\[
L^4x=w
\quad\Longleftrightarrow\quad
\pi w=0,\qquad
x=Jw+\xi,\quad \xi\in P^{12}(S).
\tag{31}
\]

The exact radical \(Z\) in (27) consists of those \([x]\in E_0\) for which

\[
L^4x=ap+\eta q+br,
\qquad bp=bq=0,
\qquad
\deg(p,q,r)=(10,11,9).
\tag{32}
\]

The factor \(1/24\) in (25) is absorbed by rescaling \(p,q,r\). Equation (32), together with (17), retains every incoming term. Equations (29)–(31) replace it by its explicit primitive obstruction and lifting equation. The form \(G_0\) from (20) must still be tested on the resulting quotient.

## Size and limitation

Assume \(\beta:\Lambda^{10}W\to\Lambda^{21}W\) is injective, as required by the sufficient wall route. Then \(b:\Lambda^9Q\to\Lambda^{20}Q\) is injective, and so is multiplication by \(b\) in degree one. Put \(h=\dim H_b^{10}\). The cone in degree ten shows that \(a:H_b^{10}\to H_b^{20}\) is injective. Duality then gives

\[
\begin{aligned}
\dim V&=64\,512\,239+h,\\
\dim E&=197\,744\,008-h,\\
\dim H_\beta^{12}&=262\,256\,247,\\
\dim E_0&=133\,231\,769-2h+k.
\end{aligned}
\tag{33}
\]

The degree-eleven cone also gives

\[
d=h+\operatorname{corank}
\left(a:H_b^{11}\to H_b^{21}\right),
\qquad h\le d.
\tag{34}
\]

The map in (34) is represented by the alternating form \(\operatorname{top}_Q(auu')\) on \(H_b^{11}\).

Thus (19) and (32) are exact structural reductions, not a small matrix certificate. The remaining domain is still roughly 133 million dimensional under a useful bound on \(d\), and its ambient primitive obstruction has dimension over 56 million. No generic-rank assumption, computation of a large matrix, or new critical injection claim is hidden in the reduction.

For the present symmetry-breaking route, the next mathematical task is to control \(k\) and \(G_0|_Z\) using an actual nonfactor \(\theta_H\) and an actual \(\beta\) with a suitable critical bound. Varying \(t\) alone cannot repair \(\ker T_\eta\). The earlier 360-dimensional pivot remains useful evidence about a particular restriction, but (1) excludes its pure linear-factor specialization from an absolute wall certificate.
