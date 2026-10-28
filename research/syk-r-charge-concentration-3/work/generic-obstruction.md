# Scope of a structural generic obstruction

Date: 2026-10-28. Status: the representation criterion and determinant-line observations below have complete arguments; independent review remains pending. The companion parity construction is complete. No generic counterexample is obtained, and RC remains unresolved.

The unit [entry](../ENTRY.md) and [exact proposition](../input/39-syk-r-charge-concentration.md) were read in full. This exploration sought an all-parameter mechanism forcing cohomology in a nonzero-index residue away from its closest central degree. It uses no finite parameter enumeration, numerical rank, or special sparse form as evidence of generic failure.

## Result

The companion [parity theorem](generic-parity-obstruction.md) proves that, for every odd $q\ge3$ and every $N\ge q$, the actual graded vector spaces $E^p=\Lambda^p\mathbb C^N$ admit an abstract degree-$q$ differential $D$ satisfying

$$
D^2=0,
\qquad
\langle Dx,y\rangle=(-1)^p\langle x,Dy\rangle,
\qquad
\langle x,y\rangle=\operatorname{vol}(x\wedge y),
$$

whose cohomology satisfies RC and the closed support window $|2p-N|\le q$. Thus the dimensions, grading, square-zero equation, and exact top-wedge adjoint signs are jointly compatible with the proposed answer. This is stronger than checking only the symmetry of one unreduced matrix.

The additional result here is that the obligatory scalar stabilizer supplies no new representation or determinant-character obstruction. More generally, all obstructions from a specified reductive stabilizer can be located precisely in the effectiveness of forced boundary representations. A genuine disproof must therefore supply additional structure of the actual exterior multiplier: for example a negative multiplicity for a non-scalar generic stabilizer, a nonzero universal class, or another shared-coefficient identity that is absent from the abstract complexes.

## Representation criterion

Let $G$ be a reductive complex algebraic group, or a finite group over $\mathbb C$. Consider fixed finite-dimensional $G$-modules

$$
T_0,T_1,\ldots,T_s
$$

and fix a proposed unique cohomology position $k$. Write $R(G)$ for their representation Grothendieck ring. A class is called effective if every irreducible multiplicity is nonnegative. Define

$$
\mathsf H=(-1)^k\sum_{i=0}^s(-1)^i[T_i],
\tag{1}
$$

and, for $0\le j<s$, define the proposed boundary classes

$$
\mathsf B_j=
\begin{cases}
\displaystyle\sum_{i=0}^j(-1)^{j-i}[T_i],&j<k,\\[6pt]
\displaystyle\sum_{i=j+1}^s(-1)^{i-j-1}[T_i],&j\ge k.
\end{cases}
\tag{2}
$$

Set $\mathsf B_{-1}=\mathsf B_s=0$.

**Proposition.** There exists a $G$-equivariant square-zero complex on the prescribed terms $T_j$, exact away from $k$, if and only if $\mathsf H$ and every $\mathsf B_j$ are effective.

**Proof.** In any such complex, let $B_j$ denote the image of the arrow $T_j\to T_{j+1}$. Splitting kernels, images, and cohomology in the semisimple category of finite-dimensional $G$-modules gives

$$
[T_j]=[B_{j-1}]+[B_j]+\mathbf1_{j=k}[H].
\tag{3}
$$

Starting below and above $k$ gives precisely (2), and the remaining central class is (1). These classes must be effective.

Conversely, choose actual modules $B_j$ and $H$ representing the effective classes. The identities (3) hold in $R(G)$, hence are realized by isomorphisms

$$
T_j\simeq B_{j-1}\oplus\mathbf1_{j=k}H\oplus B_j.
$$

Map the last summand $B_j$ identically to the first summand of $T_{j+1}$ and annihilate the other summands. This gives the required equivariant square-zero complex. $\square$

This proposition concerns an abstract complex on the given representations. It does not assert that the constructed arrows are wedge multiplication by a common form, and it does not impose a prescribed bilinear pairing. Those are separate restrictions.

For an actual generic form $C$, any reductive subgroup of its stabilizer acts on each residue complex. A negative irreducible multiplicity in (1) or (2), with $k$ the unique closest central degree, would therefore obstruct RC. To turn this into a generic disproof, the stabilizer and its action must occur generically, or the resulting identity must otherwise be proved for every coefficient. An extra stabilizer at a special form does not suffice.

It is not enough to inspect only the signed Euler class (1). A partial boundary class in (2) can fail to be effective even if (1) is effective. Conversely, after all these classes are effective, the representation data alone permit concentrated cohomology. A proposed rank-divisibility obstruction must survive this constituentwise test.

## Scalar stabilizer

Every $q$-form has the scalar stabilizer

$$
\mu_q=\{\zeta I_V:\zeta^q=1\}.
$$

In the residue with physical degrees $p_j=a+jq$, the scalar action on every term is the same one-dimensional character $\tau_a(\zeta)=\zeta^a$. Consequently

$$
[E^{p_j}]=\binom N{p_j}[\tau_a].
\tag{4}
$$

All the classes in (1)--(2) are therefore their ordinary dimension times $[\tau_a]$. At a unique closest central degree, the signed Euler dimension is $|\chi_a(N,q)|>0$. The positivity and exact sign follow from the absorbing-walk derivation reproduced in the [parity note](generic-parity-obstruction.md#index-sign).

The lower boundary dimensions in (2) are alternating sums of the binomial dimensions up to the center; the upper boundary dimensions are the corresponding sums from the top. They are nonnegative because the binomial dimensions increase toward the center from each end. The central residual dimension is the positive signed Euler index. Thus every required class is effective. The abstract parity theorem then adds the exact top-wedge adjoint signs and realizes these dimensions simultaneously across all residues.

There is therefore no additional obstruction from the mandatory scalar characters. More generally, if a stabilizer acts on all terms of one residue through this same scalar character, its representation constraint reduces to the dimension constraint already realized above. This statement makes no classification claim about generic stabilizers and does not exclude a useful non-scalar stabilizer.

For comparison, an irreducible representation $U$ of dimension $d$ in a non-scalar stabilizer acts on its isotypic terms as $U\otimes M_j$. Every equivariant arrow has rank divisible by $d$ on that isotypic part, and the cohomology dimension there is also divisible by $d$. Formulae (1)--(2) retain these constraints exactly: the multiplicities of the proposed boundaries and cohomology must be nonnegative integers. Divisibility by itself adds nothing once those multiplicities are feasible.

## Determinant line

The usual scalar-determinant obstruction needs an acyclic expected complex. In a nonzero-index residue, RC instead predicts nonzero cohomology at its central position. For any actual complex exact elsewhere, the canonical determinant identity is

$$
(\det H)^{(-1)^k}
\simeq
\bigotimes_{j=0}^s(\det E^{a+jq})^{(-1)^j}.
\tag{5}
$$

This follows directly by taking determinants in (3): each boundary determinant occurs once with each sign and cancels. In a parameter family, the same identity applies to the corresponding determinant line bundles, including the coefficient-degree twists.

When the expected cohomology is zero, its determinant is canonically the trivial line, and an acyclic-complex torsion or a square determinant can yield a scalar semi-invariant. When the expected cohomology has positive dimension, (5) supplies its determinant line instead. It does not supply a scalar polynomial without an additional trivialization. Therefore absence of a scalar invariant of a guessed degree is not by itself an obstruction in a nonzero-index residue; the proposed construction must explain how that extra trivialization is obtained.

The scalar character check in (5) is automatic. Restricted to $\mu_q$, its right side has character $\tau_a^{\chi_a}$, while the left side has character $\tau_a^{(-1)^k|\chi_a|}=\tau_a^{\chi_a}$. No character mismatch remains.

This argument does not rule out determinants or Pfaffians of additional covariant quotient maps. It identifies the missing step in using such a scalar invariant to refute RC: one must construct the actual quotient and its determinant trivialization from the common coefficient $C$, not assume them from the desired rank pattern.

## Endpoint parity

The parity theorem also records the exact reduced block in the odd-$N$ selfdual chain. Put

$$
b=\frac{N-q}{2},
\qquad
t=\sum_{j=0}^{\lfloor b/q\rfloor}(-1)^j\binom N{b-jq}.
\tag{6}
$$

After the lower exact part is cancelled, the central arrow is a form on a space of dimension $t$, symmetric when $b$ is even and alternating when $b$ is odd. Its minimum possible defect at both endpoints is

$$
\varepsilon=
\begin{cases}
0,&b\text{ even},\\
t\bmod2,&b\text{ odd}.
\end{cases}
\tag{7}
$$

Both degrees $b$ and $b+q$ lie on the allowed closed-window boundary, and this residue has zero index. Homogeneous cancellation respecting top-wedge duality cannot create another selfpaired arrow away from $2b+q=N$. For even $N$, the only fixed vertex is $N/2$; its possible alternating cohomology pairing already has the required even Euler dimension. These statements explain why the known endpoint anomalies do not imply an off-center nonzero-index failure.

## Actual generic certificate

The missing structure is exact and substantial. A degree-$q$ linear map on the exterior algebra is multiplication by one common form if and only if

$$
D(v\wedge x)=-v\wedge D(x)
\quad(v\in V).
\tag{8}
$$

Indeed (8) determines $D$ from $C=D(1)$, and oddness of $q$ gives $D(x)=C\wedge x$. The abstract constructions above do not impose (8). A shared-coefficient syzygy or quotient invariant could still force cohomology absent from those abstract models.

At the first uniform wall $N=3q+3$, $p=q+1$, the existing universal-module results give a particularly sharp disproof certificate. With

$$
S=\operatorname{Sym}((\Lambda^qV)^*),
\qquad
\mathcal C=\sum_Ic_Ie_I,
$$

the universal module $\mathcal H^{q+1}$ is torsion-free, by the incoming-cokernel argument in [the equivariant syzygy note](universal-equivariant-syzygy.md#universal-module-and-matching-label). Hence

$$
\mathcal H^{q+1}\ne0
\quad\Longleftrightarrow\quad
\mathcal H^{q+1}\otimes_S\operatorname{Frac}(S)\ne0.
\tag{9}
$$

The right side is exactly a generic off-center defect. Thus a polynomial cycle whose class is nonzero in this actual universal module would suffice; it would not be a merely special-fiber class. Conversely a generic rational class can have its denominators cleared and gives a nonzero universal class.

Under the established matching-complex identification, the equivalent certificate is a nonzero constituent

$$
[\lambda]\subset
\widetilde H_{m-1}\bigl(\mathcal M_q(qm+2q+2);\mathbb C\bigr),
\qquad \lambda_1\le3q+3.
\tag{10}
$$

The width restriction is essential. A constituent in a chain term, a coefficient channel, or unrestricted matching homology does not establish (10). The separate universal-complex branch owns the matching-ray and coefficient-Cartan analysis, so no claim about those candidate families is made here.

For odd $q\ge5$, the inherited [coefficient vanishing theorem](../../syk-r-charge-concentration/msg/matching-laplacian-coefficient-vanishing.md) already excludes such strict-lower classes through coefficient degree $m\le6p-7$. No low-degree syzygy computation in that range could yield the desired counterexample.

The exploration therefore ends with two precise findings: parity and scalar-stabilizer restrictions are compatible with RC for all admissible parameters; an obstruction must use additional exterior-multiplication structure, with (9)--(10) providing an exact generic certificate at the first wall. No such nonzero shared-coefficient class, negative generic stabilizer multiplicity, or covariant quotient obstruction has been constructed in this branch.
