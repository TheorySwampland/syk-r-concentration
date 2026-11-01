# Low response on the exterior square of a three-dimensional support

Date: 2026-11-01. Status: a new uniform derivation, pending independent review. On the accepted constant-corank-one, spanning, embedded-Pfaffian open, an auxiliary three-space \(K=\Lambda^2D\), \(\dim D=3\), with response \(c(K)\le10\) forces a simultaneous \(3\to5\) compression of the three original alternating matrices. A full unmarked incidence count excludes this compression generically for every odd \(q\ge15\). General three-spaces containing nondecomposable bivectors remain unclassified.

The unit [entry](../ENTRY.md) was reread in full. The argument uses actual matrix restrictions and retains auxiliary subspaces that depend on the net. It performs no finite physical-parameter enumeration or numerical rank test.

## Actual restriction and response filtration

Let \(\dim U=q\), and let \(\Omega_0,\Omega_1,\Omega_2:U\to U^*\) be one actual alternating net. Assume every nonzero coefficient combination has corank one, and its Pfaffian map \(P:\mathbb P^2\to\mathbb P(U)\) is spanning and injective. These are accepted generic-net properties in the present range.

Fix a three-dimensional subspace \(D\subset U\), and put

\[
K=\Lambda^2D,\qquad
F_i=\Omega_i|_D,
\qquad H=\operatorname{im}F_0+\operatorname{im}F_1+\operatorname{im}F_2,
\qquad m=\dim H.
\tag{1}
\]

The actual response space is the span of every coefficient of \(\Lambda^2(x_0F_0+x_1F_1+x_2F_2)\), applied to the whole \(\Lambda^2D\). Its dimension is exactly \(c(K)\).

Because the Pfaffian image spans \(U\), it is not contained in \(D\). Choose the first coefficient direction so that \(P([1:0:0])\notin D\). Then \(F_0\) is injective. Identify \(A=F_0D\) with \(D\), set \(N=H/A\), and let

\[
P_1,Q_1:D\longrightarrow N
\tag{2}
\]

be the projections of \(F_1,F_2\). Their combined image is \(N\), of dimension \(k=m-3\).

Filter \(\Lambda^2H\) by \(\Lambda^2A\subset A\wedge H\subset\Lambda^2H\). The \(x_0^2\) coefficients supply the full three-dimensional first layer. The \(x_0x_1,x_0x_2\) coefficients in the second layer are the image of

\[
\delta_{P_1,Q_1}:\Lambda^2D\oplus\Lambda^2D\longrightarrow D\otimes N,
\qquad
(B,C)\longmapsto BP_1^{\mathsf T}+CQ_1^{\mathsf T},
\tag{3}
\]

after a fixed harmless choice of sign and skew-matrix convention. Finally, the quadratic responses of \(P_1,Q_1\) give a subspace \(R_2\subset\Lambda^2N\). Thus

\[
\boxed{c(K)\ge3+\operatorname{rank}\delta_{P_1,Q_1}+\dim R_2.}
\tag{4}
\]

All three contributions arise from the same original matrices. The last two maps are not independent generic maps.

## Seven-dimensional image already gives eleven responses

Suppose \(k\ge4\). In a relation \(BP_1^{\mathsf T}+CQ_1^{\mathsf T}=0\), the three-by-six matrix \([B\ C]\) kills the \(k\)-dimensional image of \((P_1,Q_1)^{\mathsf T}\). Hence its rank is at most \(6-k\le2\).

Two independent nonzero skew matrices of size three have distinct one-dimensional kernels, so their horizontal concatenation has rank three. Therefore every relation has \(B,C\) proportional. A linear subspace consisting of rank-one tensors in \(\Lambda^2D\otimes\mathbb C^2\) either has a common first factor or a common second factor: the sum of two tensors with both factors independent has rank two.

If the relation space had dimension at least two and a fixed first factor \(B\), then both \(P_1,Q_1\) would kill the two-dimensional support of \(B\), making their combined image at most two-dimensional. If it had a fixed second factor, some nonzero pencil member \(sP_1+tQ_1\) would have a kernel on \(\Lambda^2D\) of dimension at least two under the map \(B\mapsto B(sP_1+tQ_1)^{\mathsf T}\). That kernel has dimension \(\binom{3-r}{2}\), where \(r\) is the rank of the pencil member. Dimension at least two forces \(r=0\), making \(P_1,Q_1\) proportional and their combined image at most three-dimensional. Both conclusions contradict \(k\ge4\). Thus

\[
\operatorname{rank}\delta_{P_1,Q_1}\ge5.
\tag{5}
\]

Also \(\dim R_2\ge3\). If a pencil member has rank three, its exterior square alone gives three dimensions. Otherwise choose a binary coefficient basis in which both members have maximal rank two. Their images span at least four dimensions, so they are disjoint two-planes and \(k=4\). The rank of their sum is at most two only if their kernel lines in \(D\) coincide. On the two-dimensional quotient by this common kernel, the two square responses lie in \(\Lambda^2\operatorname{im}P_1\) and \(\Lambda^2\operatorname{im}Q_1\), while the nonzero polar response lies in the distinct cross component. These three vectors are independent. Maximal rank one cannot span \(N\) of dimension at least four.

Equation (4) gives \(c(K)\ge3+5+3=11\). Consequently

\[
c(K)\le10\quad\Longrightarrow\quad m\le6.
\tag{6}
\]

## A six-dimensional image with an invertible quotient member

Assume \(m=6\), so \(\dim N=3\), and first suppose the quotient pencil has an invertible member. Identify \(N\) with \(D\) using it, and write \(P_1=I\), \(Q_1=T\). Then \(\dim R_2=3\), and (4) with \(c(K)\le10\) forces the mixed map (3) to have kernel dimension at least two.

Its kernel is identified with the skew matrices \(C\) satisfying

\[
TC=CT^{\mathsf T}.
\tag{7}
\]

Two independent such matrices force \(T\) to be scalar. Indeed, in dimension three their bivectors can be normalized to \(e_1\wedge e_2\) and \(e_1\wedge e_3\). Substitution of the first into (7) gives

\[
T=\begin{pmatrix}a&0&c\\0&a&f\\0&0&i\end{pmatrix};
\]

substitution of the second then gives \(c=f=0\), \(i=a\).

Thus a coefficient change makes \(Q_1=0\), while keeping \(P_1=I\). Write the full corresponding restriction as \(F_2=F_0T_0\). The \(x_0x_1\) and \(x_1x_2\) responses, both with zero top component in \(\Lambda^2N\), now contain in the middle layer the space

\[
\operatorname{Skew}_3+T_0\operatorname{Skew}_3.
\tag{8}
\]

The first layer and the \(F_1\)-square top layer already contribute three dimensions each. Thus (8) has dimension at most four. The map \((B,C)\mapsto B+T_0C\) has kernel dimension at least two, equivalently at least two independent skew \(C\) with \(T_0C=CT_0^{\mathsf T}\). The same argument proves \(T_0\) scalar.

It follows that a nonzero coefficient combination of the original matrices kills all of \(D\). Its corank is at least three, contradicting the constant-corank-one hypothesis. Therefore the invertible-quotient alternative at \(m=6\) is impossible.

## A singular quotient pencil without a common kernel

Continue with \(m=6\), but suppose every quotient pencil member has rank at most two. The maximum rank is two because the combined image has dimension three.

If (3) has a nonzero relation with independent \(B,C\), normalize them to \(e_1\wedge e_2,e_1\wedge e_3\). The matrix equation immediately gives

\[
P_1e_1=Q_1e_1=0.
\]

If a relation has proportional \(B,C\), a pencil member has rank at most one. It is not zero, because a zero member would make the combined image at most two-dimensional. Choose that rank-one member as \(Q_1\), and a rank-two member as \(P_1\). Their images are disjoint and span \(N\). The rank of \(P_1+tQ_1\) for \(t\ne0\) equals the rank of the stacked map, so its rank being at most two forces \(\ker P_1\subseteq\ker Q_1\). Again there is a common kernel line.

Thus, if the quotient pencil has no common kernel, its mixed response map has full rank six. Its quadratic response has dimension at least two: otherwise the two generic rank-two image planes would coincide, contradicting their combined three-dimensional span. Equation (4) then gives \(c(K)\ge11\).

Accordingly a remaining case with \(m=6,c(K)\le10\) must have a common quotient kernel line.

## The common-kernel quotient forces a forbidden fixed Pfaffian line

Let \(\ker P_1\cap\ker Q_1=\mathbb Ce_3\). On a complementary two-plane \(\langle e_1,e_2\rangle\), the mixed response splits as a two-dimensional image in \(\langle e_1,e_2\rangle\otimes N\), and the three-dimensional image \(e_3\otimes N\). The two former vectors are independent because \(P_1,Q_1\) are independent. Thus its dimension is exactly five.

Equation (4) forces \(\dim R_2=2\). The three-by-two linear pencil on \(D/\mathbb Ce_3\) therefore has a rank-one member. Here is a direct proof. A constant linear relation among its three maximal minors makes one two-by-two row submatrix identically singular. A two-dimensional space of rank-at-most-one two-by-two matrices has a fixed image line or a fixed kernel line. The fixed-image alternative would confine the entire three-by-two pencil image to a fixed two-plane, which is impossible. In the fixed-kernel alternative, choose columns so that the submatrix is \(\left(\begin{smallmatrix}\ell_1&0\\\ell_2&0\end{smallmatrix}\right)\), with \(\ell_1,\ell_2\) independent. Writing the last row as \((m,\ell_3)\), both nonzero minors have the common linear factor \(\ell_3\). At its zero the full pencil has rank one.

Choose that rank-one member as \(Q_1\). Since the combined image is three-dimensional, bases can now be chosen with

\[
P_1=(f_1,f_2,0),\qquad Q_1=(f_3,0,0),
\tag{9}
\]

where \(f_1,f_2,f_3\) is a basis of \(N\). Write a splitting of the full restrictions as

\[
F_0=I:D\to A,
\qquad F_1=R+P_1,
\qquad F_2=T+Q_1,
\tag{10}
\]

with \(R,T:D\to A\). In the middle layer \(A\otimes N\), the mixed space generated by \(F_0F_1,F_0F_2\) is

\[
M_0=\langle
e_1\otimes f_2-e_2\otimes f_1,
e_2\otimes f_3,
e_3\otimes f_1,e_3\otimes f_2,e_3\otimes f_3
\rangle.
\tag{11}
\]

Its dimension is five. Together with the three-dimensional bottom layer and two-dimensional top layer, it already uses the full response budget ten. Therefore every additional response with zero top component must have its middle component in \(M_0\).

The \(F_1\)-square response on \(e_2\wedge e_3\) has middle component \(-Re_3\otimes f_2\). Equation (11) forces \(Re_3\in\mathbb Ce_3\). The mixed \(F_1F_2\) response on the same bivector has middle component \(-Te_3\otimes f_2\), and forces \(Te_3\in\mathbb Ce_3\). Hence

\[
F_0e_3,\quad F_1e_3,\quad F_2e_3
\quad\text{are all proportional}.
\tag{12}
\]

Their nonzero common line is \(\mathbb CF_0e_3\). Consequently a whole projective coefficient line kills the fixed nonzero vector \(e_3\). On that line the constant-corank-one hypothesis would make every Pfaffian point equal to \([e_3]\), contradicting injectivity of the Pfaffian map. This excludes the final case \(m=6\).

Combining the preceding sections proves the actual restriction theorem

\[
\boxed{
\dim D=3,\quad c(\Lambda^2D)\le10
\quad\Longrightarrow\quad
\dim\bigl(\Omega_0D+\Omega_1D+\Omega_2D\bigr)\le5.}
\tag{13}
\]

## Full unmarked incidence

The compression in (13) is absent on a nonempty generic-net open for every odd \(q\ge15\). To see this, pad its image to a five-dimensional subspace \(H_5\subset U^*\), and put \(B=H_5^\perp\), \(\dim B=q-5\). Stratify the full flag parameter by \(j=\dim(D\cap B)\), \(0\le j\le3\). Its dimension is

\[
3(q-3)+5(q-5)-j(j+2)
=8q-34-j(j+2).
\tag{14}
\]

For a fixed flag, one alternating form satisfies \(\Omega D\subset H_5\) exactly when it vanishes on \(D\wedge B\), imposing

\[
3(q-5)-\frac{j(j+1)}2
\tag{15}
\]

independent linear conditions. The subtraction is the dimension of \(\operatorname{Sym}^2(D\cap B)\), the kernel of the wedge map from \(D\otimes B\). There are three independent original alternating forms. Subtracting (14) from three times (15), the bad-net codimension is at least

\[
\boxed{q-11-\frac{j(j-1)}2\ge q-14.}
\tag{16}
\]

The full incidence over the two Grassmannians is projective over net space; its image is closed. For \(q\ge15\), every stratum has positive codimension, so that image is proper. Intersect its complement with the accepted constant-corank-one and Pfaffian opens. The resulting nonempty actual-net open satisfies

\[
\boxed{
c(\Lambda^2D)\ge11
\quad\text{for every }D\in\operatorname{Gr}(3,U),
\qquad q\ge15\text{ odd}.}
\tag{17}
\]

Thus no coefficient-rank-three raw source whose retained conditions require \(c(K)\le10\) can have \(K=\Lambda^2D\) in this range. All source-dependent choices of \(D,H_5\) were included in the incidence. At \(q=9,11,13\), (13) is still a necessary compression, but the count (16) does not exclude it; no absence or existence is asserted there.

## Consequence for the decomposable locus

A three-dimensional linear subspace all of whose nonzero bivectors are decomposable has one of two forms: \(u\wedge V_3\), with \(V_3\) independent modulo \(u\), or \(\Lambda^2D\), \(\dim D=3\). This is the elementary Grassmann-plane classification, proved by starting with \(u\wedge v,u\wedge w\) and testing the third bivector's zero wedges with both.

The [nonrooted common-vector theorem](nonrooted-common-vector.md) excludes the first form with \([u]\) outside the Pfaffian image for all odd \(q\ge9\). The [rooted compression theorem](pfaffian-rooted-plane.md) excludes the rooted first form under \(c(K)\le10\) for odd \(q\ge21\). Equation (17) excludes the second form already for odd \(q\ge15\).

Therefore, on one common actual-net open, every remaining coefficient-rank-three raw source for odd \(q\ge21\) must have an auxiliary space containing a nondecomposable bivector. This is a genuine stratum exclusion, not a classification of every low-response three-space. It supplies no upper bound on the body coefficient-span image in eta incidence and no complete RC conclusion.
