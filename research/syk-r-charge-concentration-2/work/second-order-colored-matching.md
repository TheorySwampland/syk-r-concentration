# Second-order coefficient matching

Date: 2026-10-20. Author: Lacia research team.

Status: new direct proof, not independently reviewed. The unit's `ENTRY.md` was read in full. This extends the [ordered coefficient matching](colored-matching-route.md) by retaining an exact quadratic Schur return. Every matrix below is actual exterior multiplication, with its original shared coefficients and signs. No new RC parameter is established.

## Result

Let \(q\) be odd, let \(p\ge q\), and put \(n=2p+q\). A suitable three-color start permits the following rank certificate.

1. Process three ordinary monomial colors \(I,J,K\), in that order.
2. Remove an additional explicitly described matching of second-order pairs.
3. Continue the ordinary color-matching procedure in any order on the remaining vertices.

The total number of removed vertices is a lower bound for the generic rank of actual multiplication by a \(q\)-form on \(\Lambda^p\mathbb C^n\). The additional pairs can have a nonempty intersection, so they need not be edges of the original disjointness graph.

There are two sufficient patterns for the second step. Put

\[
\begin{aligned}
A&=I\cap J\cap K,&
B&=(I\cap J)\setminus K,&
D&=(I\cap K)\setminus J,\\
R&=I\setminus(J\cup K),&
j&=J\setminus I,&
k&=K\setminus I,
\end{aligned}
\]

and require \(j\cap k=\varnothing\). Write

\[
L=I^c\setminus(j\cup k),\qquad r=|R|.
\]

* If \(B,D\ne\varnothing\), pair
  \[
  D\cup R\cup x
  \quad\longleftrightarrow\quad
  B\cup R\cup(L\setminus x),
  \qquad |x|=p-|D|-r.
  \tag{1}
  \]
  This removes exactly
  \[
  2\binom{2p-|B|-|D|-2r}{p-|D|-r}
  \tag{2}
  \]
  additional vertices.
* If \(B=D=\varnothing\) and \(r>0\) is even, pair
  \[
  R\cup x\quad\longleftrightarrow\quad R\cup(L\setminus x),
  \qquad |x|=p-r.
  \tag{3}
  \]
  This removes exactly
  \[
  \binom{2p-2r}{p-r}
  \tag{4}
  \]
  additional vertices.

Every vertex displayed in (1) or (3) survives the first three ordinary rounds. Each pair has intersection exactly \(R\). The corresponding Schur entries are nonzero actual multiples of \(c_Jc_K/c_I\), with no independent parameter assigned to different pairs.

If \(B=D=\varnothing\) and \(r\) is odd, the two orientations cancel completely. This parity cancellation is essential.

## Exact first elimination

Index the basis of \(\Lambda^p\mathbb C^n\) by \(p\)-subsets, and use

\[
(B_H)_{XY}=\epsilon(X,H,Y)
 :=\operatorname{vol}^{-1}(e_Xe_He_Y)
\]

for the matrix of one color \(H\). A repeated coordinate makes this entry zero. All these matrices have symmetry sign \((-1)^p\).

Fix \(I\), and let

\[
P=\{X:|X|=p,\ X\cap I=\varnothing\},\qquad
Q=\{X:|X|=p,\ X\cap I\ne\varnothing\}.
\]

The block \(D_I=B_I(P,P)\) is a nonsingular signed matching. For every \(H\ne I\),

\[
B_H(P,P)=0.
\tag{5}
\]

Indeed, two disjoint \(p\)-subsets of \(I^c\) exhaust \(I^c\), so their complement color is necessarily \(I\). Thus the first pivot is exactly \(c_ID_I\), even when every other coefficient is present.

For \(J,K\ne I\), define

\[
T_{JK}=B_J(Q,P)D_I^{-1}B_K(P,Q),\qquad
E_{JK}=T_{JK}+T_{KJ}.
\tag{6}
\]

One always has

\[
T_{JJ}=0.
\tag{7}
\]

A nonzero term would require \(J\) to avoid both vertices of an \(I\)-pair. Those vertices exhaust \(I^c\), so \(J\subset I\), contradicting \(J\ne I\).

Consequently the first Schur complement is the exact expression

\[
S_Q=
\sum_{J\ne I}c_JB_J|_Q
-\frac1{c_I}\sum_{\substack{J<K\\J,K\ne I}}c_Jc_KE_{JK}.
\tag{8}
\]

There are no omitted terms of higher order. Formula (8) also exhibits the dependence among secondary coefficients: they are products of the original \(c_J\), divided by the one pivot coefficient.

## Support and exterior sign

Use the set decomposition preceding (1). A nonzero entry of \(T_{JK}\) requires \(j\cap k=\varnothing\). Its complete support is

\[
X=D\cup R\cup x,\qquad
Y=B\cup R\cup y,\qquad
x\sqcup y=L,
\quad |x|=p-|D|-r,
\tag{9}
\]

provided both endpoints belong to \(Q\). The two intermediate pivot vertices are

\[
U=k\cup y,\qquad V=j\cup x.
\tag{10}
\]

For example, the \(J\)-neighbor of \(X\) is \(U\), and the \(I\)-neighbor of \(U\) is \(V\). These conditions force every set in (9)–(10); in particular each ordered endpoint has at most one partner. The nonzero coefficient is exactly

\[
(T_{JK})_{XY}
=\frac{\epsilon(X,J,U)\epsilon(V,K,Y)}
       {\epsilon(V,I,U)}
\in\{1,-1\}.
\tag{11}
\]

Thus each entry has one actual path, rather than a sum whose sign has been discarded. Transposing the three factors in (6) gives

\[
T_{KJ}=(-1)^pT_{JK}^{\mathsf T}.
\tag{12}
\]

If \(B\cup D\ne\varnothing\), the two endpoint families in (9) have different intersections with \(I\). The two orientations therefore occupy disjoint matrix positions, and \(E_{JK}\) is a signed matching.

The coincident-orientation case requires a separate sign calculation. Suppose \(B=D=\varnothing\). Then

\[
I=A\sqcup R,\qquad J=A\sqcup j,\qquad K=A\sqcup k,
\qquad |R|=|j|=|k|=r.
\]

Group the coordinates in the order \(A,R,j,k,L\), write \(d=p-r\), and choose \(x\sqcup y=L\) with \(|x|=|y|=d\). Define \(\sigma(x,y)\) by \(e_xe_y=\sigma(x,y)e_L\). Using the grouped orientations for the colors and endpoint monomials, direct wedge reordering gives

\[
\begin{aligned}
\epsilon(X,J,U)&=(-1)^{(q-r)p}\sigma(x,y),\\
\epsilon(V,I,U)&=(-1)^{qp+rd}\sigma(x,y),\\
\epsilon(V,K,Y)&=(-1)^{(q-r)p}\sigma(x,y).
\end{aligned}
\]

Hence

\[
(T_{JK})_{XY}=(-1)^{qp+rd}\sigma(x,y).
\]

Swapping \(x,y\) multiplies this by \((-1)^{d^2}=(-1)^{p-r}\). Changing back to standard sorted bases only conjugates by fixed diagonal signs and rescales the fixed color matrices. Therefore

\[
T_{JK}^{\mathsf T}=(-1)^{p-r}T_{JK},
\qquad
\boxed{E_{JK}=(1+(-1)^r)T_{JK}}.
\tag{13}
\]

Odd \(r\) cancels, while even \(r\) doubles every edge. For \(p\ge q\) there is no surviving diagonal: a diagonal would require \(r=p\), and then \(p=q=r\) is odd, so (13) cancels it.

## Isolated return block

Consider only the actual three-color coefficient

\[
C=c_Ie_I+c_Je_J+c_Ke_K,\qquad c_Ic_Jc_K\ne0.
\tag{14}
\]

If \(B,D\ne\varnothing\), every endpoint of (1) is isolated under both direct matrices \(B_J|_Q,B_K|_Q\).

For \(X=D\cup R\cup x\), its \(J\)-neighbor is in \(P\), while \(X\cap K\supset D\ne\varnothing\), so it has no \(K\)-neighbor. For \(Y=B\cup R\cup y\), its \(K\)-neighbor is in \(P\), while \(Y\cap J\supset B\ne\varnothing\). Thus the return matching is an exact separate block of (8). Its rank is (2).

If \(B=D=\varnothing\), every endpoint \(R\cup x\) has both its \(J\)- and \(K\)-neighbors in \(P\). The same isolation holds. For even \(r>0\), its rank is (4); for odd \(r\), it is zero by (13).

For completeness, exactly one nonempty set among \(B,D\) produces no rank gain over the ordinary three-color order. Suppose \(B\ne\varnothing,D=\varnothing\). A nonzero return requires \(R\ne\varnothing\). Besides the return edge \(X\leftrightarrow Y\) in (9), there is the direct \(K\)-edge

\[
X\longleftrightarrow Z,\qquad Z=B\cup j\cup y.
\]

The vertices \(X,Y,Z\) form a separate three-vertex path: \(Y\) has no direct edge, \(Z\) meets \(J\), and neither \(X\) nor \(Z\) participates in another return edge. This path has rank two, already supplied by its \(K\)-edge. The case \(B=\varnothing,D\ne\varnothing\) is symmetric.

The remaining direct two-color matrix is also exactly controlled by ordinary matching. Select all surviving \(J\)-pairs and let \(D_J\) be their signed matching matrix. The identity

\[
B_K(\,\cdot\,,P_J)D_J^{-1}B_K(P_J,\,\cdot\,)=0
\tag{15}
\]

holds on every restriction of the selected \(J\)-pairs. A contributing \(K\)-\(J\)-\(K\) path would have \(J\)-paired middle vertices whose union is \(J^c\); \(K\) would have to avoid both, forcing \(K\subset J\) and hence \(K=J\). Therefore no such path exists.

In particular, if the \(J\)-pivot includes its internal \(K\)-entries, its inverse terminates after the linear correction:

\[
(c_JD_J+c_KB_K|_{P_J})^{-1}
=c_J^{-1}D_J^{-1}
-c_Kc_J^{-2}D_J^{-1}B_K|_{P_J}D_J^{-1}.
\tag{16}
\]

Its \(K\)-cross return still vanishes by (15). After this pivot only the surviving direct \(K\)-matching remains. Once that matching and the isolated return matching have been removed, the three-color residual is exactly zero.

It follows that, in either sufficient pattern of the result, the generic three-color rank equals the number of vertices removed by the ordinary order \(I,J,K\), plus (2) or (4). This is an equality for that three-color family, not only a lower bound.

The first pattern also applies to a principal restriction on an arbitrary coordinate subset. Select every available \(I\)-pair in that subset and retain only the return pairs (1) whose two intermediate vertices (10) were selected. Their isolation and nonzero signs are unchanged, and (15) still holds on every selected \(J\)-pair subset. The displayed binomial count is replaced by the number of retained endpoints. The coincident-orientation parity formula must not be carried unchanged to an arbitrary restriction: its two contributions can use different \(I\)-pairs, and the restriction may retain only one of them.

## Continuation with actual coefficient valuations

The isolated return can be inserted as a genuine intermediate step before further ordinary colors. This requires controlling its shared coefficient and all later returns.

Use

\[
c_I=1,\qquad c_J=s,\qquad c_K=s^2.
\tag{17}
\]

Let \(M\) be all vertices removed by the first three ordinary rounds and the isolated return matching. Let \(R_0\) be the remaining coordinate vertices. The preceding exact elimination gives zero residual on \(R_0\).

The four possible pivot scales are \(1,s,s^2,s^3\). Every Gaussian multiplier used to lift a residual coordinate into the original space has valuation at least one:

* At the \(I\)-pivot the cross entries have valuation at least one.
* At the \(J\)-pivot the remaining direct cross entries are \(K\)-entries of valuation two, while the inverse pivot has valuation at least minus one.
* The return matching is isolated from the two direct colors, and the \(K\)-pivot has no remaining direct cross edge.
* The final \(s^3\) return matching has no cross entry.

Thus the residual lifting map is the coordinate inclusion plus \(O(s)\), and the inverse principal block on \(M\) has entrywise valuation at least \(-3\).

Now choose any sequence of further, distinct colors \(H_1,\ldots,H_m\), different from \(I,J,K\), and set

\[
c_{H_i}=s^{w_i},\qquad w_i=4-2^{-i}.
\tag{18}
\]

Eliminate the same principal block \(M\) from the perturbed matrix. Its first-order contribution on \(R_0\) is

\[
\sum_i s^{w_i}B_{H_i}|_{R_0}
\quad\text{modulo entries of valuation at least }w_1+1>4,
\]

because the residual lift differs from coordinate inclusion by \(O(s)\). Every term at least quadratic in the new perturbation has valuation at least

\[
2w_1-3=4.
\]

The inverse expansion is valid because \(w_1-3>0\); every additional perturbation raises the valuation further. Consequently the actual residual has the form

\[
S_{R_0}
=\sum_i s^{w_i}B_{H_i}|_{R_0}+O(s^4).
\tag{19}
\]

Since

\[
2w_{i+1}-w_i=4,
\]

the proof of the ordinary matching theorem applies to (19), with separating valuation \(4\). Every subsequently selected ordinary pair therefore adds two to the certified rank. A finite substitution clearing all powers of two converts (17)–(18) into an actual polynomial one-parameter coefficient family.

The same elimination applies to the principal submatrix consisting of \(M\) and all subsequently selected vertices. Every pivot is invertible, and this submatrix is exhausted. Its determinant is therefore a nonzero polynomial in the original coefficient variables, which transfers the rank bound to a nonempty open in the full coefficient space.

This proves the three-step procedure stated at the beginning. It uses the products \(c_Jc_K\) forced by the physical Schur complement. It makes no claim that multiple overlapping second-order matchings can be assigned independent valuations or coefficients.

## Small exact example

The same adjacent-swap mechanism works when \(p<q\). At \(q=3,p=1,n=5\), take

\[
I=123,\qquad J=124,\qquad K=135.
\]

In the ordered basis \(e_1,\ldots,e_5\), the actual alternating matrix is

\[
B_C=
\begin{pmatrix}
0&0&0&0&0\\
0&0&0&c_K&0\\
0&0&0&0&c_J\\
0&-c_K&0&0&-c_I\\
0&0&-c_J&c_I&0
\end{pmatrix}.
\tag{20}
\]

The ordinary order \(I,J,K\) selects only \(4\leftrightarrow5\), giving rank two. Eliminating that pair gives the nonzero \(2\leftrightarrow3\) Schur entry \(c_Jc_K/c_I\). The principal determinant on \(2,3,4,5\) is \(c_J^2c_K^2\), so the actual rank is four. This is an exact five-by-five example, not a numerical matrix computation.

More generally, let \(S\) have size \(q-2\), choose four additional coordinates \(a,b,c,d\), and use

\[
I=S\cup\{a,b\},\quad
J=S\cup\{a,c\},\quad
K=S\cup\{b,d\}.
\tag{21}
\]

There are \(2p-2\) remaining spectator coordinates. Both direct \(J\)- and \(K\)-blocks on \(Q\) vanish, since \(I\setminus J\) and \(I\setminus K\) each have one coordinate and cannot meet both endpoints of a direct pair. The return matches

\[
\{b\}\cup x\longleftrightarrow\{a\}\cup(L\setminus x),
\qquad |x|=p-1.
\]

Thus the exact generic rank is

\[
\boxed{\binom{2p}{p}+2\binom{2p-2}{p-1}}.
\tag{22}
\]

There is a second direct verification. The coefficient factors as \(e_S\Omega\), where \(\Omega\) is a rank-four quadratic form for \(c_Jc_K\ne0\). Its local multiplication-rank polynomial is \(1+4z+z^2\). Including the \(2p-2\) spectators gives

\[
[z^p](1+4z+z^2)(1+z)^{2p-2},
\]

which equals (22).

At \(q=3,p=4,n=11\), (21) gives actual rank \(110\), whereas the specified ordinary order gives only \(70\). This comparison concerns that order, not the best possible ordinary color order.

## Intersecting example

At \(q=3,p=4,n=11\), take

\[
I=123,\qquad J=145,\qquad K=267.
\tag{23}
\]

Here \(B=\{1\},D=\{2\},R=\{3\}\) and \(L=\{8,9,10,11\}\). The return consists of the six pairs

\[
\{2,3\}\cup x
\longleftrightarrow
\{1,3\}\cup(L\setminus x),
\qquad |x|=2.
\tag{24}
\]

Both endpoints contain \(3\). They therefore cannot form an ordinary disjointness edge.

The ordinary rounds remove \(35,20,16\) pairs, respectively. The first number is \(\tfrac12\binom84\). In the second round an eligible vertex contains exactly one of \(2,3\), yielding \(2\binom63=40\) vertices. For the last round, the side containing \(1\) rather than \(3\) selects three of the six coordinates \(4,5,8,9,10,11\). Of its \(\binom63=20\) choices, four contain both \(4,5\), leaving the opposite side with no \(J\)-coordinate. These four were already removed. Hence the third round has sixteen pairs.

The original order certifies rank \(142\). The six isolated return pairs add twelve, giving exact three-color rank \(154\). Subset-pair enumeration of all six orders finds rank \(154\) already for the four orders not starting with \(I\). Thus this example proves improvement of the specified order and validates the intersecting return mechanism; it does not outperform every ordinary order.

For the coincident-orientation example

\[
I=123,\qquad J=145,\qquad K=167,
\tag{25}
\]

one has \(B=D=\varnothing\) and \(R=\{2,3\}\). The even-\(r\) return pairs \(R\cup x\) with \(R\cup(L\setminus x)\) for two-subsets of \(L=\{8,9,10,11\}\), giving six additional rank directions. The direct rounds have \(35,20,12\) pairs, and the exact rank is \(134+6=140\). In the third round, both \(2,3\) and \(4,5\) must be split between the two endpoints, leaving \(2\cdot2\binom42=24\) vertices.

This example improves every ordinary ordering of its three available colors. Permuting the three private two-coordinate blocks \(23,45,67\), while fixing the common coordinate \(1\) and the spectators, realizes every permutation of \(I,J,K\). All six ordinary orders therefore have the same rank \(134\), whereas the actual rank is \(140\). This comparison is restricted to the specified three-color support; it makes no claim about orders using additional colors.

## Several replacement coefficients

The shared quadratic coefficients can also be handled together in one exact family. Split \(V=A\oplus B_0\), with \(\dim A=q\) and \(\dim B_0=2p\), choose an oriented basis \(a_1,\ldots,a_q\) of \(A\), and set

\[
C=a\,\operatorname{vol}_A+
\sum_{i=1}^q(\iota_{a_i^*}\operatorname{vol}_A)b_i,
\qquad a\ne0,\quad b_i\in B_0.
\tag{26}
\]

Write \(r_0=\dim\operatorname{span}\{b_i\}\). Then, for \(r_0\ge1\),

\[
\boxed{\operatorname{rank}(C:\Lambda^pV\to\Lambda^{p+q}V)
=2\binom{2p}{p}-2\binom{2p-r_0}{p}}.
\tag{27}
\]

For \(r_0=0\), the rank is \(\binom{2p}{p}\).

Only source sectors of \(A\)-degree zero and one can interact. The first sector \(P=\Lambda^pB_0\) has its nondegenerate top-wedge pairing. Up to fixed exterior signs, the cross map from \(A\otimes\Lambda^{p-1}B_0\) is

\[
F(a_i\otimes u)=b_i u.
\]

The exact residual is a nonzero scalar times the pullback by \(F\) of the top-wedge form on \(\Lambda^pB_0\). Let \(W=\operatorname{span}\{b_i\}\). Its image is

\[
U=W\wedge\Lambda^{p-1}B_0,\qquad
\dim U=\binom{2p}{p}-\binom{2p-r_0}{p}.
\]

The orthogonal complement is

\[
U^\perp=\operatorname{Ann}_{\Lambda^pB_0}(W)
=\Lambda^{r_0}W\wedge\Lambda^{p-r_0}B_0.
\]

For \(r_0>0\), this is contained in \(U\), and its dimension is \(\binom{2p-r_0}{p-r_0}=\binom{2p-r_0}{p}\). Therefore the residual rank is

\[
\binom{2p}{p}-2\binom{2p-r_0}{p}.
\]

Adding the initial pivot proves (27). Every \(A\)-degree at least two is in the radical. This calculation treats all pairwise products of the actual replacement coefficients simultaneously; it does not sum their individual ranks.

## Scope

The hybrid procedure provides an actual principal-minor certificate and can act on intersecting survivor pairs. Its proof resolves the relevant sign cancellation and valuation collisions for one isolated three-color start.

No efficient hybrid order at an uncovered RC parameter has been constructed. The coincident-orientation example beats every ordinary order on its three-color support; the noncoincident example (23) only improves the specified order. The multi-replacement family supplies an exact calculation of colliding secondary coefficients, but is too special to meet the present wall targets. Multiple later Schur matchings, whose supports interact with existing pivots, require a further argument.
