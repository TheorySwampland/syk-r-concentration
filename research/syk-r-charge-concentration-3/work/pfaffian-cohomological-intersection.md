# The actual cohomological intersection for the second compound

Date: 2026-10-28. Status: the congruence complex, exactness at its two ends, and its identification of the second-compound kernel are proved below. They retain the actual eta quotient. They do not prove injectivity of the remaining row projection.

The unit [entry](../ENTRY.md) was reread in full. This note concerns full independent two-form entries, with the accepted [first-matrix lower-range theorem](pfaffian-second-variation.md) and [canonical eta elimination](pfaffian-canonical-second-eta.md) as input. It is separate from the scalar/body classification of the noncanonical next Tor. The [conormal bridge](spin-image-conormal-bridge.md) supplies a related presentation, but its trace-corrected map must be distinguished from the ordinary row projection used here.

## Actual coefficient and eta convention

Let q be odd, q at least seven, let U have dimension q, and let W have dimension n equal to 2q+3. Fix a generic q-form eta on W and put

$$
M=H^\bullet(\Lambda W,\eta\wedge-).
$$

All statements may be made over the fraction field of the full coefficient space of eta and of the independent two-form entries of a skew matrix Omega. The accepted first-matrix theorem gives

$$
\Omega:U\otimes M^b\longrightarrow U^*\otimes M^{b+2}
\quad\text{injective for }b\le q.
\tag{1}
$$

Exterior multiplication by the entries of Omega has even degree. Consequently ordinary matrix transpose identities apply to all matrix products below. Fix auxiliary coordinates for these products; right and left first-matrix cokernels are identified by skew transpose.

The eta Frobenius pairing identifies

$$
(M^{q+3})^*\cong M^q,
\qquad
(M^{q+1})^*\cong M^{q+2}.
\tag{2}
$$

An actual second-compound class is represented by a skew matrix a with entries in M of degree q−1 and satisfies Omega a Omega equal to zero in M. At the exterior-algebra level this says

$$
\eta a=0,\qquad
\Omega a\Omega=\eta\gamma,
\qquad
\gamma\in\Lambda^2U^*\otimes\Lambda^3W.
\tag{3}
$$

The cubic primitive is unique on the generic eta open because multiplication by eta on exterior degree three is injective there. Equation (3) is retained throughout; no equality to zero in the exterior algebra is substituted for equality to zero in M.

## An exact-ended congruence complex

Consider the complex

$$
0\longrightarrow
\operatorname{Sym}^2U\otimes M^{q-1}
\xrightarrow{J}
\operatorname{Mat}(U)\otimes M^{q+1}
\xrightarrow{L}
\Lambda^2U^*\otimes M^{q+3}
\longrightarrow0,
\tag{4}
$$

where in the fixed coordinates

$$
J(S)=S\Omega,\qquad
L(X)=\Omega X+X^{\mathsf T}\Omega.
\tag{5}
$$

The matrix L(X) is skew. Since S is symmetric and Omega is skew,

$$
LJ(S)=\Omega S\Omega+(S\Omega)^{\mathsf T}\Omega=0.
$$

**Proposition.** Both end terms of (4) are exact.

If S Omega is zero, transposition and (1) in degree q−1 show that each row of S is zero. This proves injectivity of J.

For surjectivity of L, use (2) to dualize. A dual test vector is a skew matrix b with entries in M of degree q. With the full entry pairing, the coefficient of X in

$$
\sum_{i,j} b_{ij}\wedge
\bigl(\Omega X+X^{\mathsf T}\Omega\bigr)_{ij}
$$

is minus twice Omega b. Using the half-entry pairing merely removes the factor two. Thus the dual map is one-factor multiplication by Omega on the columns of b, up to a nonzero scalar and the fixed auxiliary identifications. Equation (1) in degree q implies that this dual map is injective. Therefore L is surjective.

Define the remaining middle homology by

$$
\mathscr H_\Omega=
\frac{\ker L}
{\{S\Omega:S^{\mathsf T}=S,\ S\in\operatorname{Mat}(U)\otimes M^{q-1}\}}.
\tag{6}
$$

This is a direct construction in actual eta cohomology. No interchange of image with Tor is used.

## The ordinary row projection detects exactly the second compound

Let C in degree q+1 denote the right first-matrix cokernel,

$$
C_{\mathrm{row}}^{q+1}
=
\frac{U\otimes M^{q+1}}
{\{v\Omega:v\in U^*\otimes M^{q-1}\}}.
$$

Projection of every row defines

$$
\rho:\mathscr H_\Omega
\longrightarrow U\otimes C_{\mathrm{row}}^{q+1}.
\tag{7}
$$

It is well defined because each boundary S Omega has zero row class.

**Theorem.** There is a canonical identification, in the fixed matrix convention,

$$
\boxed{
\ker\!\left[
\Lambda^2\Omega:
\Lambda^2U\otimes M^{q-1}
\longrightarrow
\Lambda^2U^*\otimes M^{q+3}
\right]
\cong\ker\rho,
\qquad
a\longmapsto[a\Omega].
}
\tag{8}
$$

Indeed,

$$
L(a\Omega)=2\Omega a\Omega
$$

for skew a, so a second-compound kernel gives a class in (6) with zero row projection. If a Omega equals S Omega for symmetric S, equation (1) in degree q−1 implies a equals S, and then skewness and symmetry imply a equals zero. Hence the map in (8) is injective.

Conversely, if the class of X lies in the kernel of rho, each row of X is divisible on the right by Omega. By (1), there is a unique matrix b with entries of degree q−1 such that X equals b Omega. Decompose b into its symmetric part S and skew part a. The symmetric term is a boundary in (6), while

$$
L(X)=\Omega(b-b^{\mathsf T})\Omega=2\Omega a\Omega.
$$

Thus a is a second-compound kernel and represents the original class. This proves surjectivity in (8).

The theorem preserves the full cubic repair (3). It also has a polynomial version in every coefficient degree. Fix generic eta, let P be the polynomial ring in all independent entries of Omega, and form (4), (6), and (7) over P using P tensor M. Universal first-matrix injectivity makes J injective and the row division in the proof unique. The same proof gives (8) over P without localizing and without requiring L to be surjective over P. Generic surjectivity of L was used only for the dimension calculation below. Thus an arbitrary polynomial second-compound section is identified with an actual polynomial kernel of rho; it is not reduced to a coefficient-constant class.

## Dimension and the absence of a formal rank conclusion

Write

$$
a_0=\dim M^{q-1},\qquad
b_0=\dim M^{q+1},\qquad
e_0=\dim M^q.
$$

The exactness at the ends of (4) gives

$$
\dim\mathscr H_\Omega
=
q^2b_0-\binom{q+1}{2}a_0-\binom q2e_0.
\tag{9}
$$

Equation (1) also gives

$$
\dim\bigl(U\otimes C_{\mathrm{row}}^{q+1}\bigr)
=q^2(b_0-a_0).
$$

Consequently

$$
\dim\bigl(U\otimes C_{\mathrm{row}}^{q+1}\bigr)
-\dim\mathscr H_\Omega
=
\binom q2(e_0-a_0).
\tag{10}
$$

This is a capacity calculation only. It does not make rho a generic linear map, and it does not prove its injectivity. Likewise the accepted fact that the first-matrix kernel is generated as an exterior module in degrees q+1 and q+2 does not supply a lift through rho: such a lift must still respect both the symmetric boundary relation and the actual common entries of Omega.

The accepted [isotropic spin resonance](pfaffian-spin-resonance.md) gives a useful limitation on a purely formal argument. Along its infinite Pell sequence, the fixed spin specialization has actual nonzero second-compound classes despite first-matrix injectivity and the relevant canonical eta elimination. Thus these input properties alone cannot imply that rho is injective. This does not obstruct the full independent-entry family or the anisotropic repairs; it isolates which additional information a full-family argument must use.

## The exact dual lifting condition

The Frobenius dual of the middle homology has the presentation

$$
\mathscr H_\Omega^*
\cong
\frac{\{Y\in\operatorname{Mat}(U)\otimes M^{q+2}:
Y\Omega=\Omega Y^{\mathsf T}\}}
{\{\Omega b:b^{\mathsf T}=-b,\,
b\in\operatorname{Mat}(U)\otimes M^q\}}.
\tag{11}
$$

Indeed, the transpose of J sends Y to the symmetric part of minus Y Omega. Its kernel is the equation displayed in (11). The transpose of L sends a skew b to minus twice Omega b, which gives the stated boundary space.

Duality for the first-matrix cokernel identifies the source of rho's dual with q copies of the first kernel in degree q+2. In the matrix convention, its elements are exactly Y satisfying Y Omega equal to zero, and

$$
\rho^*: \{Y:Y\Omega=0\}
\longrightarrow\mathscr H_\Omega^*,
\qquad Y\longmapsto[Y].
\tag{12}
$$

Consequently a class represented by Y in (11) is in the image of (12) if and only if there is a skew b with entries in M of degree q such that

$$
\boxed{\Omega b\Omega=Y\Omega.}
\tag{13}
$$

This is an actual lifting condition. Since Y Omega is skew by (11), it asks for the same second compound in the dual degrees. It does not follow just because the first kernel is generated in degrees q+1 and q+2. In particular, replacing this lift by the assertion that the degree-q+2 first kernel spans the dual middle homology would assume the desired rank statement.

There is also an exact sequence that displays the issue without an unspecified lift. Let K2 in degree d denote the kernel of the second compound on M of degree d. Then

$$
0\longrightarrow K2^q
\xrightarrow{\,b\mapsto\Omega b\,}
U^*\otimes K_\Omega^{q+2}
\xrightarrow{\rho^*}
\mathscr H_\Omega^*
\longrightarrow (K2^{q-1})^*
\longrightarrow0.
\tag{14}
$$

The first map is injective by first-matrix injectivity in degree q. Its image is precisely the kernel of (12), by (11). The final term is the dual of (8). Thus the missing rank is not erased by passing to the adjacent first-kernel generator degree.

## The trace correction in the conormal bridge

The scalar conormal presentation uses the same congruence operator L, but its induced map into the Pfaffian first Tor is given by

$$
\theta(X)=(\operatorname{tr}X)I-X,
\tag{15}
$$

as follows from

$$
DP\bigl(\Omega X+X^{\mathsf T}\Omega\bigr)
=(\operatorname{tr}X)P-XP.
$$

The ordinary row projection in (7) uses X itself. Therefore it must not be identified with the conormal map theta. Their trace difference is precisely relevant to the corrected-versus-ordinary second-compound distinction.

At the critical body degree the conormal resolution has eta-cohomology slots of degrees q+3, q+1, q−1, two, and zero. The last two vanish on its initial eta-cohomology page, which explains the appearance of (4). Their actual exterior cochains remain present in later transfer. The direct proof of (8) neither removes those transfer terms nor claims that the derived-image correction is computed by ordinary image on cohomology.

## What the first coefficient variation actually supplies

Let a be a local second-compound section and put X equal to a Omega. For an arbitrary independent two-form direction dot Omega, differentiation gives

$$
\dot X=\dot a\,\Omega+a\,\dot\Omega,
\qquad
L(\dot X)
=-\dot\Omega X-X^{\mathsf T}\dot\Omega.
\tag{16}
$$

Thus dot X is not a class of the fixed middle homology (6): it has the explicit inhomogeneous defect in (16). Projecting its rows kills the first term dot a Omega and leaves the rows of a dot Omega, but differentiating the row quotient itself also changes its relation matrix. Discarding that change would incorrectly create a new first-matrix kernel.

The already established moving-kernel statements can become relevant only after this defect has been controlled. For example, a homogeneous equation beta F(beta) equal to zero for a coefficient-linear F is stronger than the affine lifting equation (16). The latter does not presently provide such an equation with its inhomogeneous term removed. All statements here retain the literal differentiated repair

$$
\Omega\dot a\Omega+
\dot\Omega a\Omega+\Omega a\dot\Omega
=\eta\dot\gamma.
\tag{17}
$$

The failure to obtain that homogeneous residual is the precise obstruction in this attempted coefficient-variation lift. It is not a proof that no further higher-variation argument can work.

## Remaining obligation

A full result requires proving that the actual row projection (7) is injective for full independent two-form entries, or constructing a polynomial section of its kernel that persists on that full parameter space. The exact-ended complex supplies a concrete target for coefficient variation. It does not resolve the required lifting condition.
