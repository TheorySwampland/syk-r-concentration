# A mixed extension with an exact cohomology transfer

Date: 2026-10-28. Status: the transfer, profile formula, and conditional propagation statements below are proved; the uniform rank condition is open. No new complete RC range or counterexample is claimed. Independent review remains pending.

The unit [entry](../ENTRY.md) was reread in full. The earlier [pure-bidegree obstruction](uniform-induction.md) requires a genuine mixture of exterior degrees across growing splits. The extension here has three old/new bidegrees and retains two independently chosen actual coefficient forms. Its shared new variable makes every higher perturbation correction vanish identically. This is a special structural reason, not an approximation to the inherited general two-variable transfer.

## Actual coefficient

Let $q\ge3$ be odd, let $C\in\Lambda^qV$, and choose actual coefficients

$$
B\in\Lambda^{q-1}V,\qquad D\in\Lambda^{q-2}V.
$$

Add two exterior variables x,y and set

$$
\boxed{C^+=C+y(B+xD).}
\tag{1}
$$

Thus B is even, D is odd, and all three summands in (1) have total degree q. Relative to $V\oplus\langle x,y\rangle$, their bidegrees are $(q,0)$, $(q-1,1)$, and $(q-2,2)$. No coefficient is replaced by a formal matrix or chosen independently at repeated occurrences.

Put $H=H_C(\Lambda V)$ and

$$
K=H\otimes\Lambda(x),\qquad
L=\overline B+x\overline D:K\longrightarrow K,
\qquad \deg L=q-1.
\tag{2}
$$

The bars denote the actual induced exterior multiplication maps. These are well-defined because B commutes with C and D anticommutes with C. The even operator L commutes with every exterior action on K.

**Exact transfer theorem.** The physical complex for (1) is homotopy equivalent, as a graded complex of vector spaces, to

$$
\boxed{(K\otimes\Lambda(y),\ yL).}
\tag{3}
$$

There is also an exact sequence of graded $\Lambda(V\oplus\langle x\rangle)$-modules

$$
\boxed{0\longrightarrow y\operatorname{coker}L
\longrightarrow H_{C^+}
\longrightarrow\ker L\longrightarrow0.}
\tag{4}
$$

The y shift includes the usual exterior sign in the module action. No canonical splitting of (4), or exterior-linearity of a chosen vector-space homotopy equivalence in (3), is asserted.

**Proof.** On $E=\Lambda(V\oplus\langle x\rangle)$, multiplication by $B+xD$ is an even chain map of the C-complex. Equation (1) is its mapping cone, with differential

$$
(u,yv)\longmapsto(Cu,\ y((B+xD)u-Cv)).
$$

The cone long exact sequence gives (4), including the actual incoming quotient. Alternatively choose a contraction h of the C-complex onto K. The perturbation $\Delta=y(B+xD)$ satisfies

$$
\Delta h\Delta=0,
$$

because h acts only on the old complex and each perturbation contains y. Thus the homological perturbation series is exactly $\pi\Delta i=yL$, proving (3). The existence of this vector-space equivalence does not discard the module extension in (4). $\square$

In particular, at every degree k,

$$
h_{C^+}^k=
\dim\ker(L:K^k\to K^{k+q-1})
+\dim\operatorname{coker}(L:K^{k-q}\to K^{k-1}).
\tag{5}
$$

## Exact even-dimensional propagation

Suppose $\dim V=N$ is even and C is an RC witness. Write

$$
p=\frac{N-q+1}{2},\qquad
A=H_C^p,\qquad J=H_C^{p+1}.
$$

All old cohomology lies in degrees $p,\ldots,p+q-1$. Top-wedge duality identifies

$$
H_C^{p+q-1}=A^*,\qquad H_C^{p+q-2}=J^*.
$$

Only two homogeneous pieces of L can be nonzero:

$$
T_0:A\longrightarrow A^*\oplus J^*,\qquad
T_0(a)=(\overline Ba,\overline Da),
\tag{6}
$$

$$
T_1:J\oplus A\longrightarrow A^*,\qquad
T_1(j,a)=\overline Dj+\overline Ba.
\tag{7}
$$

The ordering of the target components in (6) is the ordinary and x component of $K^{p+q-1}$. Equation (7) is the x component of $K^{p+q}$. All other potential targets lie beyond K's support.

The two maps have equal rank. Indeed the bilinear form

$$
b_B(a,a')=\operatorname{top}(Baa')
$$

is $(-1)^p$-symmetric, and the two appearances of D are transposed by the top pairing. Consequently (7) is the transpose of (6), after reordering a source factor and multiplying that factor by a harmless sign. Put

$$
\rho=\operatorname{rank}T_0=\operatorname{rank}T_1.
$$

**Profile theorem.** If $P_C(t)=\sum_k h_C^k t^k$, then

$$
\boxed{
P_{C^+}(t)=(1+t)^2P_C(t)
-\rho t^p(1+t)(1+t^q).}
\tag{8}
$$

The four subtractions occur in degrees $p,p+1,p+q,p+q+1$. Formula (5) proves (8) directly; in particular it retains both incoming and outgoing effects of each actual map.

The new even-dimensional closed window is $[p+1,p+q]$. Equation (8) therefore gives the exact equivalence

$$
\boxed{
C^+\text{ satisfies RC in dimension }N+2
\quad\Longleftrightarrow\quad T_0\text{ is injective}.}
\tag{9}
$$

Both outside groups have dimension $\dim A-\rho$; every other group is already inside the required window. Even dimensions have no zero-index residue, so no exceptional residue has been omitted.

## A positive profile transition realized by the actual transfer

Write $h_j=\dim H_C^{p+j}$ for $0\le j\le q-1$, and suppose (6) is injective. The new profile $g_j=\dim H_{C^+}^{p+1+j}$ is

$$
g_0=h_0+h_1,\qquad
g_j=h_{j-1}+2h_j+h_{j+1}\ (1\le j\le q-2),\qquad
g_{q-1}=h_{q-2}+h_{q-1}.
\tag{10}
$$

Thus one actual mixed extension realizes the positive tridiagonal transition with endpoint diagonal entries one, interior diagonal entries two, and off-diagonal entries one. This is a consequence of the actual rank condition, rather than an index matrix substituted for the differential.

The reflection-symmetric profile subspace contains the zero eigenvector $((-1)^j)_j$. The ordinary super Euler identity removes that component. The remaining eigenvalues are exactly

$$
2+2\cos\left(\frac{(2r-1)\pi}{q}\right),
\qquad1\le r\le\frac{q-1}{2},
$$

as required by the earlier [type-count theorem](uniform-induction.md#a-positive-stationary-transfer-needs-growing-type-space). For example, the full tridiagonal eigenvector at angle $\theta=k\pi/q$ has entries $\sin((j+\tfrac12)\theta)$; reflection symmetry selects odd k, including the zero mode $k=q$. This computation does not prove the needed column rank.

## Uniform kernel condition and the all-N conclusion

The remaining uniform condition for this architecture is precise:

> For every odd q and every even $N\ge q+1$ for which the RC open is nonempty, a generic C in that open admits actual B,D for which $\ker\overline B\cap\ker\overline D=0$ on its bottom cohomology.

If this condition holds, RC follows for every allowed q,N. For fixed q, a nonzero q-volume on q variables, with one spectator, is an RC witness at $N=q+1$. Apply (9) successively to obtain all larger even dimensions. One spectator then supplies the intervening odd dimensions by upper semicontinuity, and $N=q$ is immediate. Each constructed witness defines a nonempty rank open in the full coefficient space; no genericity claim is confined to the common-y family.

This is a conditional all-dimensional theorem. The condition is a mixed-degree column statement on actual cohomology, and is not established here by dimension counting or by the faithfulness of the whole coefficient family.

## Repair of a small even radical

For fixed C and B, write $R_B=\ker\overline B\subset A$. Equation (9) reduces to

$$
\overline D|_{R_B}\text{ injective}.
\tag{11}
$$

This separates the larger even pairing from its remaining radical without assigning independent entries to either map. In particular, if $\dim R_B\le1$ and the entire degree-$(q-2)$ coefficient action has zero common kernel on A, then generic actual D satisfies (11). For a one-dimensional radical, nonvanishing at its generator is one nonempty open condition in the D coefficient space.

There is an intrinsic sufficient condition for the collective faithfulness used here.

**Bottom-generation lemma.** Suppose H is generated over $\Lambda V$ by $A=H_C^p$. Then both coefficient families

$$
\Lambda^{q-1}V\curvearrowright A,
\qquad \Lambda^{q-2}V\curvearrowright A
$$

have zero common kernel.

**Proof.** If all B kill a class $a\in A$, top duality gives

$$
\operatorname{top}(Baa')=0\qquad(B\in\Lambda^{q-1}V,\ a'\in A).
$$

The top pairing on the ambient exterior algebra is perfect, so $aa'=0$ literally for every representative $a'$ of A. Products of cycle representatives are independent of their boundary representatives, since $Ca=Ca'=0$. Bottom generation says

$$
\operatorname{Ann}(C)=(C)+\Lambda V\,\widetilde A.
$$

Hence a annihilates the whole ideal $\operatorname{Ann}(C)$. The exterior algebra is Frobenius, so $\operatorname{Ann}(\operatorname{Ann}(C))=(C)$, and a is a boundary. If every D kills a, every product vD also kills a; these products span $\Lambda^{q-1}V$. The same conclusion follows. $\square$

Thus bottom generation together with an even pairing of corank at most one suffices for one propagation step. A parity-minimal even pairing would have precisely this corank bound: $b_B$ is symmetric when p is even and alternating when p is odd. Neither parity-minimal rank nor bottom generation for every generic RC coefficient has been proved.

## Generation preserved in the nondegenerate branch

There is an exact inheritance result when $\overline B:A\to A^*$ is invertible.

**Theorem.** If old H is generated in bottom degree p and $\overline B$ is invertible, then the cohomology of (1) is generated in its new bottom degree $p+1$, for every actual D.

**Proof.** The column (6) is injective. In degree $p+1$, the kernel of (7) is the graph

$$
\Gamma(J)=\{j-x\overline B^{-1}\overline Dj:j\in J\}.
\tag{12}
$$

In degrees $p+j$ with $j\ge2$, L is zero and $\ker L$ is the whole $H^{p+j}\oplus xH^{p+j-1}$. Since H is generated by A, its positive tail is generated by J. The vectors (12) generate that entire kernel tail: their x multiples give xJ, old-vector multiplication gives $H^{p+2}$ modulo xJ, and induction gives every higher piece. Thus $\ker L$ is generated by (12) in degree $p+1$.

The cokernel of L is a quotient of K, which is generated by A. Therefore $y\operatorname{coker}L$ is generated by yA in the same degree. Lift the graph generators through the exact module sequence (4), and include yA. These elements generate the whole extension H. This proof uses the module exact sequence, not an unproved module splitting of (3). $\square$

The seed at $N=q+1$ is bottom-generated. Therefore bottom generation propagates through every step for which this nondegenerate branch can be realized. It cannot be asserted at every step merely from parity: an odd-dimensional alternating bottom pairing is necessarily singular.

In the corank-one branch, (11) still proves RC, but the projection of $\ker T_1$ to J has codimension one. Additional source-generation compatibility is needed to extend the last theorem. Leaving that compatibility open is essential; the rank repair does not by itself establish the next strong seed.

## Relation to the general mixed transfer

The companion [dual Koszul construction](dual-koszul-transfer.md) treats the genuinely mixed bidegrees $(1,q-1)$ and $(q-1,1)$ and retains its complete finite transfer. Its higher corrections have a monotone bidegree, and an explicit family realizes a first nonzero endpoint correction at arbitrarily high order. Thus a fixed truncation of that broader transfer is not uniformly valid.

The common-y extension (1) has a different exact property: every correction after the first repeats y and vanishes. It therefore provides a finite propagation mechanism, with the unresolved difficulty localized in the actual column (6), rather than in omitted higher corrections. Proving a uniform version of (11), or a strong seed law preserving the corank-one generation data, remains the next requirement for this route.
