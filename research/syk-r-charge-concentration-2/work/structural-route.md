# Structural route

Date: 2026-10-20.

This route began independently from the current [entry](../ENTRY.md) and [problem](../input/39-syk-r-charge-concentration.md), before reading previous research. The main outcome is a precise two-variable induction criterion, a universal obstruction to its simplest cubic instance, and a small mixed-product rank witness for a known quintic case. It does not prove RC in full.

## Two-variable extension

Let \(V\) have even dimension \(N\), let \(C\in\Lambda^qV\), and let \(B\in\Lambda^{q-2}V\), with \(q\) odd. On \(V'=V\oplus\langle x,y\rangle\), set
\[
C'=C+x\wedge y\wedge B.
\]
The summands \(x\Lambda V\) and \(y\Lambda V\) are separate copies of the \(C\)-complex. The remaining summands form the mapping cone of multiplication by \(B\). Consequently,
\[
H_{C'}^p\cong (H_C^{p-1})^{\oplus2}\oplus K^p,
\]
where
\[
0\longrightarrow
\operatorname{coker}\!\left(B:H_C^{p-q}\longrightarrow H_C^{p-2}\right)
\longrightarrow K^p
\longrightarrow
\ker\!\left(B:H_C^p\longrightarrow H_C^{p+q-2}\right)
\longrightarrow0.
\]
The splitting of this short exact sequence as vector spaces need not be canonical.

Suppose \(H_C\) is supported in
\[
L=\frac{N-q+1}{2}\le p\le U=\frac{N+q-1}{2}.
\]
Then the only possible degrees of \(H_{C'}\) outside the desired interval \([L+1,U+1]\) are \(L\) and \(U+2\). Their vanishing is equivalent to
\[
B:H_C^L\longrightarrow H_C^{U-1}
\quad\text{injective},
\qquad
B:H_C^{L+1}\longrightarrow H_C^U
\quad\text{surjective}.
\]
Exterior duality identifies these conditions. Thus one boundary injection suffices.

## Cubic obstruction

The ansatz \(C'=C+xyB\) cannot produce a concentration witness at \((N',q)=(8,3)\), despite RC holding there.

For \(B\ne0\), choose a basis with \(B=z\), and write
\[
C=\tau+z\omega
\quad\text{on}\quad V=W\oplus\langle z\rangle,\qquad \dim W=5.
\]
If \(C'\) were concentrated in degrees \(3,4,5\), the direct summands \(xH_C\) and \(yH_C\) would force \(H_C\) to be supported in \(2,3,4\). The one-variable mapping-cone sequence is
\[
0\longrightarrow
\operatorname{coker}\!\left(\omega:H_\tau^{p-3}\longrightarrow H_\tau^{p-1}\right)
\longrightarrow H_C^p
\longrightarrow
\ker\!\left(\omega:H_\tau^p\longrightarrow H_\tau^{p+2}\right)
\longrightarrow0.
\]
At \(p=2\), this embeds \(H_\tau^1\) in \(H_C^2\) by \([\alpha]\mapsto[z\alpha]\). Multiplication by \(z\) kills this subspace. On the other hand,
\[
\Lambda^1W\longrightarrow\Lambda^4W,\qquad \alpha\longmapsto\tau\wedge\alpha
\]
is represented, after top-wedge duality, by an alternating \(5\times5\) matrix. Therefore \(H_\tau^1\ne0\). The required map \(z:H_C^2\to H_C^3\) cannot be injective.

If \(B=0\), concentration of \(C'\) would again force \(H_C\) into degrees \(2,3,4\), whereas the residue index forces \(\dim H_C^2=9\); this group survives unchanged in degree \(2\) of \(H_{C'}\). Thus this case also fails.

The same mechanism obstructs the extension from dimension \(10\) to dimension \(12\): the restriction \(\tau\) has dimension \(9\), and its unavoidable degree-three endpoint cohomology produces \(z\)-torsion in \(H_C^4\). In that case the relevant alternating matrix has size \(84\), contains \(\tau\) in its kernel, and hence has nullity at least \(2\); quotienting by \(\langle\tau\rangle\) leaves nonzero cohomology.

This is an obstruction to the stated construction, not a counterexample to RC. In a general extension \(C+x\gamma+y\delta+xyB\), the terms involving one new variable can remove the obstruction.

## Mixed-product criterion

Write \(\operatorname{ann}(D)^j=\ker(D:\Lambda^jV\to\Lambda^{j+\deg D}V)\). Fix a degree \(p\). Assume
\[
H_B^p=0,
\qquad
\operatorname{ann}(BC)^{p-2}=(B,C)^{p-2},
\qquad
\operatorname{ann}(BC)^{p-q+2}=(B,C)^{p-q+2}.
\]
Then
\[
B:H_C^p\longrightarrow H_C^{p+q-2}
\]
is injective.

Indeed, suppose \(C\alpha=0\) and \(B\alpha=C\beta\). Multiplying by \(B\) gives \(BC\beta=0\), so the first annihilator condition permits
\[
\beta=B\gamma+C\delta.
\]
Because \(B\) and \(C\) are odd,
\[
B(\alpha+C\gamma)=0.
\]
The vanishing of \(H_B^p\) gives \(\alpha+C\gamma=B\eta\). Applying \(C\) now gives \(BC\eta=0\), so the second annihilator condition permits \(\eta=B\kappa+C\lambda\). Therefore
\[
\alpha=-C\gamma-CB\lambda,
\]
which is zero in \(H_C^p\).

At the first missing uniform wall, \(N=3q+1\) and \(p=q+1\), the two annihilator degrees are \(q-1\) and \(3\). For \(q\ge7\), the first condition is impossible: its kernel would have dimension at most \(N\), while the map has dimensions
\[
\binom{3q+1}{q-1}\longrightarrow\binom{3q+1}{4},
\]
and the dimension difference already exceeds \(N\). Thus this sufficient condition cannot provide a uniform proof. It does not imply that the boundary injection itself fails.

## Quintic witness

For \(N=16,q=5,p=6\), the mixed-product conditions become
\[
\operatorname{ann}(BC)^4=B\Lambda^1V,
\qquad
\operatorname{ann}(BC)^3=\langle B\rangle.
\]
Here \(B\) is cubic and \(C\) is quintic.

The first condition is witnessed by a finite-field computation:
\[
\operatorname{rank}\!\left(BC:\Lambda^4\mathbb F_{32003}^{16}
\longrightarrow\Lambda^{12}\mathbb F_{32003}^{16}\right)
=1804=1820-16.
\]
The coefficients were drawn using Python's `Random(20261020)` in the basis order recorded in the script. The matrix is the symmetric top-wedge pairing on \(\Lambda^4V\). Its entries are computed directly from \(BC\), not inferred from a conjectured rank formula.

The initial sample took about \(2.2\) seconds for product construction, matrix construction, and rank. A nonzero minor modulo the prime proves that the corresponding integer polynomial minor is nonzero in characteristic zero. On the generic locus where \(B:\Lambda^1V\to\Lambda^4V\) is injective, the forced kernel has dimension \(16\), so this gives the required nonempty open condition.

The degree-three condition follows from the degree-four one provided \(B:\Lambda^2V\to\Lambda^5V\) is injective. If \(\alpha\in\operatorname{ann}(BC)^3\), then \(\alpha\wedge v\in B\Lambda^1V\) for every \(v\). Thus
\[
\alpha\wedge v=B\wedge T(v)
\]
for a linear map \(T:V\to V\). Multiplying by \(u\), exchanging \(u,v\), and using injectivity on \(\Lambda^2V\) gives
\[
u\wedge T(v)+v\wedge T(u)=0.
\]
Putting \(u=v\) in characteristic zero shows that \(T(v)\) is proportional to \(v\) for every \(v\), hence \(T\) is scalar. Consequently \(\alpha\) is proportional to \(B\).

Together with generic cubic exactness \(H_B^6=0\) in dimension \(16\), and generic quintic concentration in dimension \(16\), this gives a two-variable witness for quintic concentration in dimension \(18\). These input cases were already established in the existing research, and the resulting parameter pair is also already covered there. The contribution is the smaller rank certificate and the structural reduction, not new parameter coverage.

The saved [script](structural-route/mixed-product-witness.py) and [coefficient record](structural-route/mixed-product-witness.json) reproduce the calculation. From the repository root:

```sh
uv run --no-project sage -python research/syk-r-charge-concentration-2/work/structural-route/mixed-product-witness.py --output /tmp/syk-mixed-product-check.json
```

## Remaining gap

For \(q\ge5\), the relation \(B^2=0\) does not itself obstruct the required two boundary maps: their source and target degrees form disjoint arrows. However, concentration for \(B\) does not imply the required injection on \(H_C\). The spectral sequence for the inhomogeneous differential \(C+B\), starting from \(H_C\), has possible higher operations of degree
\[
k(q-2)-(k-1)q=q-2k.
\]
A boundary class can survive multiplication by \(B\) and disappear under a later operation. A uniform induction would need a separate argument that those first boundary kernels vanish, or a method to control the additional terms in a general two-variable extension.
