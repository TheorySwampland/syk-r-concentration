# The full raw second-compound kernel lies in the body ideal square

Date: 2026-11-01. Status: the complete common-open containment below follows from five whole-channel injections, including the new $M_{1,2}$ and $M_{0,4}$ theorems. It applies to arbitrary coefficient rank and every full symplectic multiplicity. The resulting raw kernel may still be nonzero; eta injection, the first wall, and RC remain open.

The [entry](../ENTRY.md) was reread in full. The physical exterior grading and the exact body presentations are retained throughout. This is an assembly of whole-channel results on the same actual-net parameter space, not an inference from low-rank source exclusions.

## Physical body and actual raw map

Fix $q=2h+1\ge9$, put $r=h+1$, and let $E$ be symplectic of dimension $2r$. Set

$$
Z=E\otimes H,\qquad\dim H=2,
\qquad\dim Z=4r=2q+2.
\tag{1}
$$

Let $\mathcal L=\langle B_+,B_0,B_-\rangle\subset\Lambda^2Z$ be the complete invariant body three-space. Its members act by actual exterior multiplication. Write $S=\operatorname{Sym}(\mathcal L)\cong\mathbb C[x,y,z]$, giving each $S$ variable physical exterior degree two, and let $\mathcal I=(\mathcal L)\subset\Lambda Z$ be the exterior ideal they generate.

For an auxiliary space $U$ of dimension $q$, the full actual-net parameter space is

$$
\mathcal N_h=(\Lambda^2U^*)^3.
$$

Every point determines one actual alternating matrix $\Omega=xA_++yA_0+zA_-$. Its literal raw second compound is

$$
K_\Omega=\Lambda^2\Omega:
\Lambda^2U\otimes\Lambda^{q-1}Z
\longrightarrow
\Lambda^2U^*\otimes\Lambda^{q+3}Z.
\tag{2}
$$

The same three matrices occur in every quadratic coefficient. No independently generic compound is substituted.

## Exact relative degree of every physical source channel

The accepted [complete body decomposition](../../syk-r-charge-concentration-3/work/spin-body-decomposition.md) writes a channel as

$$
V_{\operatorname{Sp}(E)}(2^a,1^b)\otimes M_{s,b},
\qquad s=r-a-b\ge0.
\tag{3}
$$

Its minimal $S$ generator is $\operatorname{Sym}^bH$, with its fixed determinant twist, in physical exterior degree $2a+b$. At the even source degree $q-1=2h$, only even labels $b=2c$ occur. The critical relative polynomial degree is exactly

$$
\boxed{d=\frac{2h-(2a+2c)}2=h-a-c=s+c-1.}
\tag{4}
$$

The same channel in the target of (2) has relative degree $d+2$. Solving (4) gives

$$
a=h-d-c,\qquad s=d+1-c.
\tag{5}
$$

Thus $0\le c\le d+1$, with the additional physical requirement $a\ge0$. These identities determine all source channels at a given relative degree; they do not discard a primitive label or a multiplicity.

At $d=0$, the complete list is $M_{1,0}$ and $M_{0,2}$. At $d=1$, it is $M_{2,0}$, $M_{1,2}$, and $M_{0,4}$. Explicitly:

| Relative degree | $(a,b,s)$ | Complete multiplicity module | Whole-channel input and range |
| --- | --- | --- | --- |
| $0$ | $(h,0,1)$ | $M_{1,0}$ | [Bare-channel anisotropy](../../syk-r-charge-concentration-3/work/spin-compound-anisotropy.md), $h\ge3$ |
| $0$ | $(h-1,2,0)$ | $M_{0,2}$ | [Adjacent primitive injection](../../syk-r-charge-concentration-3/work/spin-compound-adjacent-primitive.md), equation (16), $h\ge2$ |
| $1$ | $(h-1,0,2)$ | $M_{2,0}$ | [Complete first-interior scalar injection](https://github.com/TheorySwampland/research-atlas-cache/blob/e2eebb6e4c082f76f1e357648eac7e90867335c5/problem/0039-syk-r-charge-concentration/attempt/20261028-pfaffian-response-nine/work/first-interior-compound.md), Theorem 1.1, $h\ge4$ |
| $1$ | $(h-2,2,1)$ | $M_{1,2}$ | [Complete first-depth injection](first-depth-axial.md), $h\ge3$ |
| $1$ | $(h-3,4,0)$ | $M_{0,4}$ | [Complete depth-zero label-four injection](depth-zero-four-injection.md), equation (14), $h\ge3$ |

Every row uses its full critical source and target. The common physical range is $h\ge4$, because that is the stated range of the inherited $M_{2,0}$ theorem. No extension to $h=3$ is inferred from the stronger ranges of the other four rows.

## One common actual-net open

Each of the five whole-channel results supplies a nonempty Zariski-open subset of the same affine space $\mathcal N_h$. A witness for one row need not be the witness for another. Since $\mathcal N_h$ is irreducible, their finite intersection

$$
\mathcal U_h=\bigcap_{\text{five channels}}\mathcal U_{\text{channel}}
\tag{6}
$$

is nonempty and open for every fixed $h\ge4$.

For $\Omega\in\mathcal U_h$, the map (2) preserves the full $\operatorname{Sp}(E)$ isotypic decomposition: the body operators are invariant and the auxiliary matrices act only on $U$. On each channel it is the literal multiplicity map tensored with the identity on the entire symplectic factor. Thus the injectivity in the table annihilates the whole projection of an arbitrary raw kernel vector to every relative-degree-zero or relative-degree-one channel, even when that vector mixes channels and has unrestricted coefficient rank.

Consequently

$$
\ker K_\Omega\subseteq
\Lambda^2U\otimes
\bigoplus_{d\ge2}
V_{\operatorname{Sp}(E)}(2^a,1^{2c})\otimes(M_{s,2c})_d.
\tag{7}
$$

## The remaining direct sum is exactly the ideal-square piece

Every full module $M_{s,2c}$ is generated in relative degree zero, with its actual Cartan relation module retained. Hence, in each degree,

$$
S_2(M_{s,2c})_{d-2}=(M_{s,2c})_d
\quad(d\ge2),
\tag{8}
$$

whereas the same image is zero for $d<2$. Equation (8) follows from homogeneous generation; it does not assert that the source is free or that the relation module has no syzygy.

The body $S_2$ action is precisely multiplication by two members of $\mathcal L$. Therefore the source-space direct sum in (7) is exactly

$$
(\mathcal I^2)^{q-1}
=\mathcal L^2\wedge\Lambda^{q-5}Z
=\sum_{i,j\in\{+,0,-\}}B_iB_j\wedge\Lambda^{q-5}Z.
\tag{9}
$$

The superscript on the ideal denotes its physical exterior-degree component. In particular every term on the right has degree $4+(q-5)=q-1$, the actual source degree in (2).

Combining (7)–(9) proves the full containment

$$
\boxed{
\ker\!\left[
\Lambda^2\Omega:
\Lambda^2U\otimes\Lambda^{q-1}Z
\longrightarrow\Lambda^2U^*\otimes\Lambda^{q+3}Z
\right]
\subseteq
\Lambda^2U\otimes(\mathcal I^2)^{q-1}
\qquad(q\ge9\text{ odd},\ \Omega\in\mathcal U_h).
}
\tag{10}
$$

This concerns the complete raw kernel on the retained even body $Z$, including every physical label, all symplectic multiplicities, and every coefficient rank. The two initial relative-degree layers have been removed simultaneously on one actual-net open.

## Exact next layer and limitation

At relative degree two, (5) gives

$$
(a,b,s)=(h-2-c,2c,3-c),
\qquad0\le c\le\min(3,h-2).
\tag{11}
$$

Thus the next complete multiplicity modules are $M_{3,0}$, $M_{2,2}$, $M_{1,4}$, and $M_{0,6}$ whenever physically present. This identifies the next whole-channel layer; it does not assert its injection.

Containment (10) is not vanishing of the raw kernel. Nor is it an eta-cohomology statement: arbitrary eta, spectator terms, incoming boundaries, primitive repairs, and the higher corrected differential must remain in the subsequent reduction. In particular a test annihilating the whole body ideal square would be blind on the remaining source. No first-wall or all-dimension RC conclusion follows from (10) alone.
