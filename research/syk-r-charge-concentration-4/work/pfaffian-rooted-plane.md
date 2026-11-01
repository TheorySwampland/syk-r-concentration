# The exact response of a Pfaffian-rooted plane

Date: 2026-11-01. Status: the response formula, generic saturation theorem, rooted three-space exclusion for odd q at least twenty-one, and scalar quotient consequence below have complete symbolic derivations; independent review is pending. They retain a single actual net and a source-dependent Pfaffian root. They do not classify every low-response auxiliary plane.

The [entry](../ENTRY.md) was read in full. The accepted actual-net open has constant corank one and an embedded Pfaffian map \(P:\mathbb P^2\to\mathbb P(U)\). The [rank-three response comparison](eta-higher-rank.md) and [scalar depth-three theorem](scalar-determinant.md) provided the initial motivation. The subsequent [rank-three shadow closure](rank-three-shadow-closure.md) supplies \(c(K)\le10\) for every remaining rank-three raw source, making the whole rooted-three-space exclusion below directly applicable. No finite physical-parameter enumeration or numerical rank test is used.

## Literal rooted response

Let \(q=\dim U\ge9\) be odd and let

\[
\Omega(x,y,z)=xX+yY+zZ
\]

be one actual alternating net. Choose a coefficient point \(t=[1:0:0]\), let \(u\) span \(\ker X\), and let

\[
L=u\wedge\langle v,w\rangle\subset\Lambda^2U
\tag{1}
\]

be a two-dimensional auxiliary plane. The classes of v,w in \(U/\mathbb Cu\) are independent. Put

\[
f=Yu,\qquad g=Zu,\qquad
a=Xv,\ b=Xw,\ c=Yv,\ d=Zv,\ e=Yw,\ k=Zw.
\tag{2}
\]

Because \(Xu=0\), the complete second-compound response on \(u\wedge v\) is

\[
xy\,f\wedge a+xz\,g\wedge a+y^2f\wedge c
+yz(f\wedge d+g\wedge c)+z^2g\wedge d,
\tag{3}
\]

and on \(u\wedge w\) it is

\[
xy\,f\wedge b+xz\,g\wedge b+y^2f\wedge e
+yz(f\wedge k+g\wedge e)+z^2g\wedge k.
\tag{4}
\]

The x-squared response is zero for both generators. If \(T=S_2\) is the six-dimensional quadratic coefficient space and \(\mathrm{ev}_t\in T^*\) is evaluation at t, then

\[
\boxed{L\otimes\mathbb C\mathrm{ev}_t\subseteq\ker C_L,
\qquad c(L)\le10.}
\tag{5}
\]

This is why response at most ten cannot simply be declared absent for a generic net. It occurs on an actual geometric family. The relation in (5) uses the same coefficient point for both auxiliary generators.

## Generic equality and the actual parameter dimension

For generic actual net, a dense open set of its rooted planes satisfies

\[
\boxed{c(L)=10,\qquad
\ker C_L=L\otimes\mathbb C\mathrm{ev}_t.}
\tag{6}
\]

Here is one symbolic witness proving the relevant nonvanishing uniformly in q. Choose nine independent vectors

\[
u,v,w,v',w',s_1,s_2,s_1',s_2'
\]

and use their dual covectors. Define

\[
\begin{aligned}
X={}&v^*\wedge(v')^*+w^*\wedge(w')^*
+s_1^*\wedge(s_1')^*+s_2^*\wedge(s_2')^*
+X_{\rm rest},\\
Y={}&u^*\wedge(s_1')^*+v^*\wedge w^*,\\
Z={}&u^*\wedge(s_2')^*+v^*\wedge s_1^*+w^*\wedge s_2^*.
\end{aligned}
\tag{7}
\]

The remaining dimension q−9 is even, and \(X_{\rm rest}\) is any symplectic form on those remaining directions. Thus X has exactly the kernel \(\mathbb Cu\). In (2), the eight covectors

\[
f,g,a,b,c,d,e,k
= (s_1')^*,(s_2')^*,(v')^*,(w')^*,w^*,s_1^*,-v^*,s_2^*
\]

are independent. The ten vectors in (3)–(4) are then independent: eight are distinct coordinate wedges, and the two mixed vectors have respectively the new coordinates \(f\wedge d\) and \(f\wedge k\). This proves (6) at one point of the universal rooted incidence. It is a fixed symbolic block construction for all q, not a rank certificate for a sampled physical instance.

The universal incidence of a net, a coefficient point t, its one-dimensional kernel, and a two-plane in the quotient by that kernel is irreducible on the corank-one open. The nonvanishing condition just exhibited therefore holds on a nonempty open, and hence on a dense open of the rooted-plane family for a full generic net. Its intersection with the accepted global Pfaffian-map open is nonempty.

For a fixed net on that open, the rooted family is parameterized without generic finite ambiguity by

\[
t\in\mathbb P^2,\qquad
V_2\in\operatorname{Gr}(2,U/\mathbb CP(t)),
\qquad L=P(t)\wedge V_2.
\tag{8}
\]

Indeed L determines its unique common vector line \(\mathbb CP(t)\), and the embedded Pfaffian map determines t. Its dimension is exactly

\[
\boxed{2+2(q-3)=2q-4.}
\tag{9}
\]

The lower-response locus is a proper closed determinantal subset of this actual irreducible family. Consequently

\[
\boxed{\dim\{\text{rooted }L:c(L)\le9\}\le2q-5}
\tag{10}
\]

for a full generic net. This is a bound on this actual auxiliary stratum. It is not yet a bound on the body coefficient-span image or on the total eta incidence.

## Exact common-factor saturation

The following statement uses the full Pfaffian-spanning property and is uniform over every rooted plane of the same net. Put \(F=\langle f,g\rangle\subset U^*\). The accepted Pfaffian embedding makes f,g independent.

**Common-factor theorem.** If a constant bivector \(B\in\Lambda^2U\) has all of its quadratic responses in \(F\wedge U^*\), then B is divisible by u:

\[
\boxed{\operatorname{im}C_B\subseteq F\wedge U^*
\quad\Longrightarrow\quad B\in u\wedge U.}
\tag{10a}
\]

For a generic coefficient point s, the map \(\pi_F\Omega(s):U\to U^*/F\) has kernel exactly \(\langle u,P(s)\rangle\). Both vectors are in its kernel: \(\Omega(s)u\in F\), and \(\Omega(s)P(s)=0\). Its rank is q−2 because \(F\cap\operatorname{im}\Omega(s)\) has dimension one generically. Otherwise both f and g would annihilate the entire Pfaffian image, contradicting its spanning property. Therefore the vanishing of \(\Lambda^2(\pi_F\Omega(s))B\) implies

\[
B\in\langle u,P(s)\rangle\wedge U.
\]

Modulo u, this says that \(\bar B\) is divisible by every generic \(\overline{P(s)}\). The Pfaffian image spans \(U/\mathbb Cu\), so three such independent vectors can be chosen. A bivector divisible by three independent vectors is zero. Hence \(\bar B=0\), proving (10a).

For a rooted plane L, define its actual response saturation by

\[
\operatorname{Sat}(L)=
\{B\in\Lambda^2U:\operatorname{im}C_B\subseteq R_L\},
\qquad R_L=\operatorname{im}C_L.
\tag{10b}
\]

It is a linear subspace containing L. Equations (3)–(4) and (10a) give

\[
\operatorname{Sat}(L)\subseteq u\wedge U.
\tag{10c}
\]

There is a concrete test that makes this inclusion sharp. Put

\[
T_{R_L}=\{a'\in U^*:f\wedge a'\in R_L,
\ g\wedge a'\in R_L\}.
\tag{10d}
\]

It always contains \(\langle Xv,Xw\rangle\). If \(u\wedge v'\in\operatorname{Sat}(L)\), the xy and xz responses in (3) force \(Xv'\in T_{R_L}\). Thus

\[
\boxed{T_{R_L}=\langle Xv,Xw\rangle
\quad\Longrightarrow\quad\operatorname{Sat}(L)=L.}
\tag{10e}
\]

The equality in (10e) holds at the same witness (7). Indeed the ten displayed response vectors give

\[
R_L\cap(f\wedge U^*)
=\langle f\wedge a,f\wedge b,f\wedge c,f\wedge e\rangle,
\]

\[
R_L\cap(g\wedge U^*)
=\langle g\wedge a,g\wedge b,g\wedge d,g\wedge k\rangle.
\]

There is no \(f\wedge g\) term. Since the eight covectors in the witness are independent, their simultaneous inverse image in (10d) is precisely \(\langle a,b\rangle\).

On the constant-response-ten stratum, \(R_L\) is a vector bundle and the minimum-kernel-dimension condition \(\dim T_{R_L}=2\) is open. Intersecting its nonempty open with the Pfaffian-spanning open proves the following actual-net result for every odd q at least nine:

\[
\boxed{\text{For a generic net and a generic rooted plane }L,
\quad c(L)=10,\quad\operatorname{Sat}(L)=L.}
\tag{10f}
\]

The exceptional rooted planes, where either c is at most nine or the saturation can grow, lie in a proper closed subset of the rooted family and therefore have dimension at most \(2q-5\). The explicit closed exceptional set may be taken as the complement of \(c=10,\dim T_{R_L}=2\); it can be larger than the actual saturation-jump locus.

In particular, an auxiliary three-space K with \(c(K)\le10\) cannot contain a rooted plane in this good open. Otherwise \(c(L)=10\) would give \(R_K=R_L\), so \(K\subseteq\operatorname{Sat}(L)=L\), a contradiction. This is independent of any scalar-body projection.

## A whole rooted three-space forces compression

Now let

\[
K=u\wedge V_3,\qquad \dim V_3=3\text{ modulo }u,
\qquad u=P(t),\qquad c(K)\le10.
\tag{10g}
\]

Retain \(F=\langle Yu,Zu\rangle\), and put \(A=XV_3\), so \(\dim A=3\). Let

\[
j=\dim(A\cap F)\in\{0,1,2\},\qquad H_0=A+F,
\qquad \dim H_0=5-j.
\]

The xy and xz responses span \(F\wedge A\), of dimension

\[
d_0=6-\frac{j(j+1)}2
=\begin{cases}6,&j=0,\\5,&j=1,\\3,&j=2.\end{cases}
\tag{10h}
\]

In the quotient \(N_0=U^*/H_0\), let \(C,D:V_3\to N_0\) be the projections of Y and Z. The y-squared, yz, and z-squared responses modulo \(F\wedge H_0\) have precisely the image of

\[
\mathcal S(C,D):V_3^{\oplus3}\longrightarrow N_0^{\oplus2},
\qquad(c,d,e)\longmapsto(Cc+Dd,\ Cd+De).
\tag{10i}
\]

Thus \(c(K)\ge d_0+\operatorname{rank}\mathcal S(C,D)\).

Write \(k=\dim(\operatorname{im}C+\operatorname{im}D)\) and let r be the maximum rank of the pencil spanned by C,D. Then

\[
\operatorname{rank}\mathcal S(C,D)\ge k+r
\ge\left\lceil\frac{3k}{2}\right\rceil.
\tag{10j}
\]

To prove the first inequality, change the binary basis so that C and D both have rank r. The rank of (10i) is unchanged: this is the contraction map of the pencil with a symmetric binary coefficient matrix. The first and third source summands give the independent subspaces \(\operatorname{im}C\oplus0\) and \(0\oplus\operatorname{im}D\), of total dimension 2r. Modulo their sum, the middle summand has image of dimension at least \(\dim\operatorname{im}D/(\operatorname{im}C\cap\operatorname{im}D)=k-r\). This proves \(k+r\). The second inequality follows from \(k\le2r\).

Since c is at most ten, (10h)–(10j) force k at most 2,3,4 for j=0,1,2 respectively. In every case,

\[
\dim\bigl(F+XV_3+YV_3+ZV_3\bigr)
=\dim H_0+k\le7.
\]

Set \(R_4=\langle u,V_3\rangle\). We have proved the literal same-net compression

\[
\boxed{\Omega_iR_4\subseteq H_7\quad(i=0,1,2)
\text{ for some seven-space }H_7\subset U^*.}
\tag{10k}
\]

The subspace can be padded to dimension seven when necessary. The root condition \(\Omega(t)u=0\), with \(u\in R_4\), remains part of the assertion.

## Generic exclusion of the rooted compression

The actual compression in (10k), together with its root, is absent on a nonempty net open whenever q is at least twenty-one.

For the incidence count, put \(B_0=H_7^\perp\), of dimension q−7, and stratify by \(i=\dim(R_4\cap B_0)\), where \(0\le i\le4\). The flag parameter has dimension

\[
\dim\{(R_4,B_0):\dim(R_4\cap B_0)=i\}
=11q-65-i(i+3).
\tag{10l}
\]

For a fixed flag, one alternating form vanishes on \(R_4\wedge B_0\), imposing

\[
4(q-7)-\frac{i(i+1)}2
\tag{10m}
\]

independent linear conditions. The subtraction is exactly the kernel \(\operatorname{Sym}^2(R_4\cap B_0)\) of \(R_4\otimes B_0\to\Lambda^2U\). There are three independent forms.

Choose the root point in \(\mathbb P^2\) and the kernel line \(\mathbb Cu\subset R_4\). If u is outside \(B_0\), these choices contribute five parameters, and the extra equation \(\Omega(t)u=0\) imposes six further independent linear conditions. If u is in \(R_4\cap B_0\), they contribute \(i+1\) parameters, and the extra equation imposes \(i+3\) conditions. These ranks follow by evaluating a form already vanishing on \(R_4\wedge B_0\): its value at u ranges respectively over \(H_7\cap u^\perp\), of dimension six, or over \(H_7\cap R_4^\perp\), of dimension \(i+3\).

Subtracting the parameter dimensions gives the following lower bounds for bad-net codimension:

\[
\begin{array}{ll}
u\notin B_0:&q-18-\dfrac{i(i-3)}2,\qquad0\le i\le3,\\[4pt]
u\in B_0:&q-17-\dfrac{i(i-3)}2,\qquad1\le i\le4.
\end{array}
\tag{10n}
\]

Their minimum is q−19. The incidence is projective over net space before the finite intersection stratification, so its image is closed. It is proper for every odd q at least twenty-one. Intersect with the accepted actual-net opens to obtain

\[
\boxed{q\ge21\text{ odd},\quad\Omega\text{ generic}
\quad\Longrightarrow\quad
c(P(t)\wedge V_3)\ge11
\text{ for every }t,V_3.}
\tag{10o}
\]

This assertion is uniform over source-dependent roots and three-spaces. Thus, whenever the retained raw-source conditions require \(c(K)\le10\), the entire Pfaffian-rooted common-factor three-space stratum is excluded in this range. It is stronger than an assertion about one fixed triple of coefficient points or one chosen auxiliary plane.

It also has a consequence for three-spaces not initially assumed to share a factor. If such a K with \(c(K)\le10\) contains any rooted plane L with \(c(L)=10\), then \(R_K=R_L\subset F\wedge U^*\). The common-factor theorem (10a) forces \(K\subset u\wedge U\), contradicting (10o). Hence for odd q at least twenty-one, every rooted plane inside a remaining K must have response at most nine, on the actual locus bounded in (10).

## The body quotient forced by an exact rooted plane

Let a rank-three raw source have auxiliary span K containing a rooted plane L satisfying (6). Let \(\alpha\) be the complementary body coefficient, as in equation (5) of [the response comparison](eta-higher-rank.md). Suppose its quadratic body shadow is \(\sigma=6\) and \(\operatorname{rank}m_\alpha\le4\).

The exact projection formula gives

\[
\dim\bigl(D_x\cap(L\otimes T^*)\bigr)
=6-\operatorname{rank}m_\alpha.
\]

The left side is at most two by (6). Therefore

\[
\boxed{\operatorname{rank}m_\alpha=4,\qquad
D_x\cap(L\otimes T^*)=L\otimes\mathbb C\mathrm{ev}_t.}
\tag{11}
\]

Write \(B=T\mathcal S\) for the six-dimensional actual body target. Equation (11) is equivalently the following exact quotient condition:

\[
\boxed{I_t(2)\mathcal S\subseteq T\alpha,\qquad
\mathcal S/\mathbb C\alpha\xrightarrow{\sim}B/(T\alpha),}
\tag{12}
\]

where the second arrow is multiplication by any quadratic whose value at t is one. It is independent of that choice because \(I_t(2)\) is the space of quadratics vanishing at t. To prove (12), dualize (11): the annihilator of \(T\alpha\) in \(B^*\) maps isomorphically onto the two-dimensional space \(L\otimes\mathrm{ev}_t\), so all multiplication by \(I_t(2)\) vanishes in the quotient, and the remaining two complementary coefficients give its full dual rank.

The statement is a point-supported quotient of the actual truncated body module. The quadratic evaluation relation is not replaced by an arbitrary two-dimensional relation space.

## Scalar depth three excludes the forced exact-rooted alternative

This section is a retained local body consequence. The [complete scalar rank-three theorem](scalar-three-chain.md) now excludes the entire scalar raw projection, so this section is not an additional unresolved scalar branch or an additional RC range.

Use the scalar depth-three normalization from [the determinant note](scalar-determinant.md). Its source is the six-dimensional space \(T\) of symmetric three-by-three matrices, its quadratic target is identified with T by multiplication by the invariant quadratic, and multiplication is the symmetric bilinear operation \(R_A(B)\) given there.

The nondegenerate pairing

\[
g(A,B)=\operatorname{tr}A\operatorname{tr}B+2\operatorname{tr}(AB)
\tag{13}
\]

makes every \(R_A\) self-adjoint. This follows by substituting the operator formula: \(g(R_A(B),D)\) is symmetric in all three matrices A,B,D. Thus the dual of the quotient condition (12), with \(N_\alpha=\ker R_\alpha\), implies that for some line \(\ell\subset T\),

\[
R_\gamma(\mathcal S)\subseteq\ell
\qquad\text{for every }\gamma\in N_\alpha.
\tag{14}
\]

The actual line in (14) is the g-dual of evaluation at t. The following argument excludes every line, so no distinction between null and nonnull coefficient points is needed.

**Scalar lemma.** Suppose \(\alpha\ne0\), \(\operatorname{tr}\alpha=\det\alpha=0\), and \(\operatorname{rank}R_\alpha=4\). For every line \(\ell\subset T\), the space of matrices B satisfying \(R_\gamma(B)\in\ell\) for all \(\gamma\in\ker R_\alpha\) has dimension at most two.

First suppose \(\alpha\) has distinct eigenvalues. Up to an orthogonal change of basis and nonzero scalar, take

\[
A=\operatorname{diag}(1,-1,0),\qquad
J=\operatorname{diag}(1,1,-6),\qquad
K=E_{12}+E_{21}.
\]

The exact multiplication formula gives

\[
\ker R_A=\langle J,K\rangle,\qquad
\ker R_J=\langle A,K\rangle,\qquad
\ker R_K=\langle A,J\rangle.
\tag{15}
\]

All three operators have rank four. Each inverse image of a line under \(R_J\) or \(R_K\) has dimension at most three. If their intersection had dimension at least three, it would equal both inverse images and contain the three-space \(\langle A,J,K\rangle\). But

\[
R_K(K)=\tfrac4{35}\operatorname{diag}(4,4,-1),\qquad
R_J(J)=\tfrac45\operatorname{diag}(-4,-4,31)
\tag{16}
\]

are independent. They cannot both lie in \(\ell\).

The remaining rank-four case is principal nilpotent. In a basis with bilinear-form Gram matrix

\[
G=\begin{pmatrix}0&0&1\\0&1&0\\1&0&0\end{pmatrix},
\]

take

\[
N=\begin{pmatrix}0&1&0\\0&0&1\\0&0&0\end{pmatrix},\quad
P=N^2,\quad J_0=\operatorname{diag}(3,-4,3),\quad
M=\begin{pmatrix}0&0&0\\1&0&0\\0&1&0\end{pmatrix}.
\]

These are G-self-adjoint matrices, which give the same symmetric-matrix calculation after a change to an orthonormal basis. A general G-self-adjoint matrix is

\[
B=\begin{pmatrix}a&b&c\\d&e&b\\f&d&a\end{pmatrix}.
\]

Direct substitution gives

\[
7R_N(B)=
\begin{pmatrix}
6d/5&4a+3e&4b\\
2f&16d/5&4a+3e\\
0&2f&6d/5
\end{pmatrix}.
\tag{17}
\]

Thus \(\ker R_N=\langle P,J_0\rangle\), while

\[
\ker R_{J_0}=\langle N,M\rangle,\qquad
R_P(M)=\tfrac27N,\qquad g(N,M)=4.
\tag{18}
\]

If the joint inverse image of \(\ell\) under \(R_P,R_{J_0}\) had dimension at least three, it would equal the at-most-three-dimensional inverse image under \(R_{J_0}\). It would therefore contain N,M. Equation (18) forces \(\ell=\mathbb CN\). Self-adjointness and \(M\in\ker R_{J_0}\) show that N is not in \(\operatorname{im}R_{J_0}\), because \(g(N,M)\ne0\). Its inverse image is then just the two-dimensional kernel, a contradiction.

For completeness, these cases exhaust the premise. A traceless singular symmetric matrix either has distinct eigenvalues \(a,-a,0\), or is nilpotent. A nonzero rank-one self-adjoint nilpotent is orthogonally equivalent, up to scale, to P above; its multiplication operator has rank three and is excluded by the rank-four premise. A rank-two nilpotent has one Jordan block of length three and is orthogonally equivalent, up to scale, to N. This follows by choosing a Jordan chain and normalizing its nonzero end-to-end pairing. The scalar lemma is proved.

Now the scalar determinant theorem chooses a nonzero \(\alpha\in\mathcal S\) with trace and determinant zero in every scalar coefficient three-space. If its complementary auxiliary plane is rooted and has response exactly ten, (11) forces rank four, while (12)–(14) contradict the scalar lemma. Therefore

\[
\boxed{\text{The low-response plane forced by such a scalar coefficient}
\text{ cannot lie in the exact-response-ten rooted stratum.}}
\tag{19}
\]

If it is rooted at all, it must lie in the lower-response locus bounded in (10). Nonrooted auxiliary planes with response at most ten remain separate. If the entire scalar rank-three source is eliminated by a stronger body theorem, (19) becomes a retained structural explanation rather than an additional RC range.

## Remaining use

Equations (3)–(6) describe the complete response on the dense rooted stratum, and (9)–(10) give its actual parameter dimension and a strict dimension drop for extra relations. Equation (12) is the body condition imposed by the same Pfaffian root whenever the complementary coefficient has rank at most four and the joint shadow is six.

No bound on all nonrooted low-response planes is claimed. The auxiliary dimension in (10) is not substituted for a body coefficient-span dimension in eta incidence. A rank-three source may also have larger quadratic shadow or a complementary coefficient of rank five or six, in which case (11) need not hold. The remaining analysis must preserve those cases and the actual tensor correlation.
