# Maximal rank of an odd-dimensional symplectic power

Date: 2026-10-23. Author: Lacia research team.

Status: a uniform theoretical deduction, not independently reviewed. The unit [entry](../ENTRY.md) was reread in full. No finite exterior instance, enumeration, or numerical rank calculation was used.

For a fixed maximal-rank two-form on an odd-dimensional space, one actual multiplier is generically injective on the row and surjective on the dual column. The proof retains the original boundary space by computing multiplication in the actual quotient by that multiplier. It does not establish joint injectivity of a bounded collection of columns.

## Statement

Let

\[
q=2s+3\ge5,\qquad
\dim R=3q-2=6s+7.
\]

Fix a two-form \(\Omega\in\Lambda^2R\) of maximal rank \(3q-3\), and put \(D=\Omega^s\).

**Theorem.** A nonempty Zariski open of actual coefficients \(\gamma\in\Lambda^qR\) satisfies

\[
\boxed{\qquad
Dh\in\gamma\Lambda^{q-3}R,
\quad h\in\Lambda^qR
\quad\Longrightarrow\quad h\in\mathbb C\gamma.
\qquad}
\tag{1}
\]

Consequently,

\[
\boxed{
\begin{aligned}
D &:H_\gamma^q\longrightarrow H_\gamma^{2q-3}
&&\text{is injective},\\
D &:H_\gamma^{q+1}\longrightarrow H_\gamma^{2q-2}
&&\text{is surjective}.
\end{aligned}}
\tag{2}
\]

The good open is in the full coefficient space, so it intersects the accepted lower-gap open. For any fixed finite family of maximal-rank two-forms, the conclusions hold simultaneously on a nonempty coefficient open.

## Actual quotient

Choose a splitting

\[
R=W\oplus\mathbb Cz,
\qquad
w:=\dim W=3q-3=6s+6,
\qquad n=w/2=3s+3,
\]

such that \(\Omega\) is symplectic on \(W\), and write \(L=\Omega\wedge-\). Every coefficient has the unique expression

\[
\gamma=\beta+z\alpha,
\qquad
\beta\in\Lambda^qW,
\quad\alpha\in\Lambda^{q-1}W.
\tag{3}
\]

The source component of the quotient algebra by \(D\) is

\[
\mathcal B
=(\Lambda R/(D))^{q-3}
=\mathcal B_\alpha\oplus z\mathcal B_\beta,
\qquad
\mathcal B_\alpha=\Lambda^{q-3}W/\mathbb CL^s,
\quad
\mathcal B_\beta=\Lambda^{q-4}W.
\tag{4}
\]

Hard Lefschetz gives

\[
L^s:\Lambda^qW\xrightarrow{\sim}\Lambda^{2q-3}W,
\qquad
L^s:\Lambda^{q-1}W\hookrightarrow\Lambda^{2q-4}W.
\]

The latter map misses exactly the Lefschetz summand \(L^{s-1}P_W^{q+1}\). Therefore

\[
\boxed{\qquad
(\Lambda R/(D))^{2q-3}
\cong z\mathcal T,
\qquad
\mathcal T=L^{s-1}P_W^{q+1}\cong P_W^{q+1}.
\qquad}
\tag{5}
\]

For representatives \(u\in\Lambda^{q-3}W\), \(v\in\Lambda^{q-4}W\), one has

\[
\gamma(u+zv)=\beta u+z(\alpha u-\beta v).
\]

Thus multiplication by \(\gamma\) between the two actual quotient components is precisely

\[
\Phi_{\beta,\alpha}:\mathcal B_\alpha\oplus\mathcal B_\beta
\longrightarrow\mathcal T,
\qquad
(u,v)\longmapsto\pi_{\mathcal T}(\alpha u-\beta v).
\tag{6}
\]

This formula is defined for unrestricted \(\beta,\alpha\). In particular, \(\alpha L^s\) has zero projection to the higher primitive degree \(q+1\), so (6) respects the quotient in (4).

## Primitive coefficient witness

Restrict only for the witness argument to

\[
\mathcal A_\beta=P_W^q,
\qquad
\mathcal A_\alpha=P_W^{q-1}.
\]

Write

\[
\begin{aligned}
a_\beta&=\binom wq-\binom w{q-2},
&a_\alpha&=\binom w{q-1}-\binom w{q-3},\\
b_\beta&=\binom w{q-4},
&b_\alpha&=\binom w{q-3}-1,\\
c&=\binom w{q+1}-\binom w{q-1}.
\end{aligned}
\tag{7}
\]

Every irreducible source summand has nonzero coupling to \(\mathcal T\). Here is a direct construction, with a Darboux basis \(e_i,f_i\), \(1\le i\le n\).

The odd source decomposes as

\[
\mathcal B_\beta
=\bigoplus_{j=0}^{s-1}L^{s-1-j}P_W^{2j+1}.
\]

Take \(v_j=L^{s-1-j}e_1\cdots e_{2j+1}\). Choose \(J\subseteq\{1,\ldots,2j+1\}\) with \(|J|=j\), and a disjoint set \(T\) of pair indices with \(|T|=q-j\). Then \(\beta=f_Je_T\) is primitive of degree \(q\). The unpaired product

\[
\rho=e_{\{1,\ldots,2j+1\}\setminus J}e_T
\]

is primitive of degree \(q+1\). Its symplectic complement has \(s-1\) pair indices. The product \(\beta v_j\) already contains the \(j\) pairs from \(J\), and \(L^{s-1-j}\) fills all the remaining ones. Hence

\[
\beta v_j\in\mathbb C^\times L^{s-1}\rho.
\tag{8}
\]

For the even source,

\[
\mathcal B_\alpha
=\bigoplus_{j=1}^{s}L^{s-j}P_W^{2j}.
\]

Take \(u_j=L^{s-j}e_1\cdots e_{2j}\), choose \(|J|=j-1\) within these indices, and choose a disjoint \(T\) with \(|T|=q-j\). The coefficient \(\alpha=f_Je_T\) is primitive of degree \(q-1\), and the same count gives

\[
\alpha u_j\in\mathbb C^\times L^{s-1}\rho,
\qquad \rho\in P_W^{q+1}.
\tag{9}
\]

All choices exist throughout the displayed ranges: the required disjoint-set inequalities reduce to \(j\le s-1\) in (8) and \(j\le s\) in (9). These are actual exterior products, not independent entries of a matrix.

## Weighted balance

Use invariant Hermitian inner products for a compact symplectic subgroup. The coefficient representations \(\mathcal A_\beta,\mathcal A_\alpha\) are inequivalent irreducibles, the target is irreducible, and all source summands above are pairwise inequivalent. Their source Gram scalars are positive by (8) and (9). Rescale the inner product on each source summand so that the total source Gram operator is the identity.

Let \(B=b_\beta+b_\alpha\). Traces and irreducibility then give

\[
G_{\mathcal A}
=\frac{b_\beta}{a_\beta}I_{\mathcal A_\beta}
\oplus
\frac{b_\alpha}{a_\alpha}I_{\mathcal A_\alpha},
\qquad
G_{\mathcal T}=\frac Bc I_{\mathcal T}.
\tag{10}
\]

For completeness, let \(Y\subseteq\mathcal B\) be a smooth affine rank-\(r\) stratum for maps \(\mathcal A_\beta\oplus\mathcal A_\alpha\to\mathcal T\), and let \(d=\dim Y\). Differentiating local coefficient-kernel sections shows that the tensor vanishes on the tangent space to \(Y\), the coefficient kernel, and the left kernel. For the three commuting slot projections, the sum is at most \(2I\) on the tensor. Put

\[
\lambda=\max\left\{\frac{b_\beta}{a_\beta},\frac{b_\alpha}{a_\alpha}\right\}.
\]

The three projection traces are respectively \(d\), at least \(B-\lambda r\), and \(B-(B/c)r\). Consequently

\[
\boxed{\qquad
\dim Y\le\theta r,
\qquad
\theta=\lambda+\frac Bc.
\qquad}
\tag{11}
\]

No scalar-Gram assertion on the entire reducible coefficient slot is needed.

## Uniform slope

Set \(A_0=\binom wq\) and

\[
u=\frac{\binom w{q-2}}{A_0}
=\frac{2s+3}{2(4s+5)}\le\frac5{18}.
\]

The next two downward binomial ratios give

\[
\frac{b_\beta}{a_\beta}
<\frac{u}{4(1-u)}
\le\frac5{52}<\frac13.
\]

Also,

\[
\frac{\binom w{q-3}}{\binom w{q-1}}
=\frac{(2s+2)(2s+1)}{(4s+5)(4s+6)}<\frac14,
\]

so \(b_\alpha/a_\alpha<1/3\). For the total source size,

\[
\frac{b_\alpha}{A_0}<\frac5{36},
\qquad
\frac{b_\beta}{A_0}<\frac5{72},
\qquad
\frac B{A_0}<\frac5{24}.
\]

Finally,

\[
\frac c{A_0}
=\frac{4s+3}{2s+4}-\frac{2s+3}{4s+4}
=\frac32-\frac5{2s+4}-\frac1{4s+4}
\ge\frac{13}{24}
\qquad(s\ge1).
\]

Therefore

\[
\boxed{\qquad
\theta<\frac13+\frac5{13}=\frac{28}{39}<1.
\qquad}
\tag{12}
\]

The source Gram identity ensures that every nonzero source parameter has positive coefficient rank. A projective rank-\(r\) stratum has dimension at most \(\theta r-1\), while its vanishing imposes \(r\) linear conditions on the coefficient pair. The bad-pair incidence therefore has dimension at most

\[
\dim(\mathcal A_\beta\oplus\mathcal A_\alpha)
-(1-\theta)r-1.
\]

Projection over the projective source proves generic injectivity of (6) on the primitive coefficient slice.

## Full coefficient and boundary alignment

Injectivity of (6) is a matrix-rank open condition in the unrestricted spaces \(\Lambda^qW\oplus\Lambda^{q-1}W\). The primitive calculation supplies an actual point of that open. Thus the good set is nonempty in the full coefficient space \(\Lambda^qR\); no claim about intersecting a separate open inside the restricted primitive slice is required.

Suppose \(Dh=\gamma b\), with \(h\in\Lambda^qR\), \(b\in\Lambda^{q-3}R\). In the actual quotient by \(D\), injectivity of (6) gives \(b=tD\). Hence

\[
D(h-t\gamma)=0.
\]

Ambient multiplication by \(D\) is injective on \(\Lambda^qR\): on the \(W\)-part it is the isomorphism already used in (5), and on the \(z\)-part it is the injective map \(L^s:\Lambda^{q-1}W\to\Lambda^{2q-4}W\). Therefore \(h=t\gamma\), proving (1).

Applying (1) to cycle representatives proves the row injection in (2). The perfect exterior cohomology pairing in dimension \(3q-2\) identifies its dual with the displayed column map, since the even multiplier \(D\) can be moved between paired factors without a sign. This proves column surjectivity. Neither step requires a claim about primitive cycles being disjoint from boundaries.

For finitely many fixed maximal-rank two-forms, each good coefficient open is nonempty by a linear change of basis. Their finite intersection in the full affine coefficient space is nonempty.

## Exact single-column defect

Intersect the good open with the accepted lower-gap open. Exterior duality and the incoming ranks then give

\[
\begin{aligned}
\dim H_\gamma^{q+1}
&=\binom{3q-2}{q+1}-\binom{3q-2}{q-3}-(3q-2),\\
\dim H_\gamma^{2q-2}
=\dim H_\gamma^q
&=\binom{3q-2}{q}-\binom{3q-2}{q-2}-1.
\end{aligned}
\]

Surjectivity therefore determines the kernel exactly. With \(w=3q-3\),

\[
\boxed{\quad
\dim\ker\bigl(D:H_\gamma^{q+1}\to H_\gamma^{2q-2}\bigr)
=\left[\binom w{q+1}-\binom w{q-1}\right]
+\binom w{q-2}-\binom w{q-4}-w.
\quad}
\tag{13}
\]

This is maximal rank for one column, not column injectivity. A bounded-family theorem must still control intersections of these actual kernels as the maximal-rank two-form varies. The present result does not provide such an intersection bound.
