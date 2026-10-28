# Exclusion of a full beta first kernel with one fixed line

Date: 2026-10-28. Status: the full beta case of a two-dimensional generic first-compatible kernel is excluded below. The proof retains its fixed invisible line and allows the second-compatible line to move and cancel against it. It uses the actual Cartan codimension theorem and the completed full beta exclusion on a fixed source subspace. Other classifications of a two-dimensional first kernel are not silently included.

The unit [entry](../ENTRY.md) was reread in full. No finite physical parameter enumeration or numerical rank certificate is used. All preceding notes remain unchanged.

## Actual branch

Put $p=2s\ge4$. Fix the actual generic base and first layers on the common open supporting the cited results, and let $K\subseteq K_1$ be a fixed source subspace of dimension $p+2$.

Assume the full beta response has an exact sequence

$$
0\longrightarrow\mathbf k z\longrightarrow K
\xrightarrow{\lambda}\Lambda^pH\longrightarrow0,
\qquad\dim H=p+1,
\tag{1}
$$

where $z\ne0$ is fixed, invisible to every free first direction, and compatible with the constant first term. The corrected coefficient response is

$$
\Gamma_k(\theta)=q\lambda_k(\theta_a)
\tag{2}
$$

for the same nonzero $q$ in the actual joint-column quotient. Under a volume identification $\Lambda^pH\simeq H^*$, suppose the complete affine first equation is

$$
\Phi_\tau(k)=q\otimes(B_\tau+B_0)\lambda(k),
\tag{3}
$$

with every alternating map $B_\tau:H^*\to H$ supplied by the actual critical omitted coefficient. The constant skew map $B_0$ is retained.

This is the full beta case with one fixed first-compatible line. The statement does not assume that the eventual global kernel is fixed. In fact a possible generic global line may combine the fixed vector $z$ with the moving Pfaffian generator of (3).

**Theorem.** On the actual coefficient open in use, a generic omitted tuple has no global kernel section whose line value belongs to the first-compatible kernel of (3).

## Translation and the complete second map

The map from the critical omitted slot to alternating matrices is surjective. Translate that actual omitted coefficient by a fixed preimage of $B_0$. After this change of coordinates, the first equation is homogeneous in $B$, while the complete second obstruction is still a polynomial of degree at most two in all translated omitted variables.

Choose linear coordinates

$$
\mathcal E=\Lambda^2H\oplus\mathcal E',
\qquad\tau=(B,y),
$$

and a fixed linear complement $K=\mathbf k z\oplus K_0$. Identify $K_0\simeq H^*$ through (1). For $n=p+1=2s+1$, write

$$
\operatorname{Pf}(B)=(f_1(B),\ldots,f_n(B))
$$

for the vector of maximal Pfaffians, with signs chosen so that $B\operatorname{Pf}(B)=0$. Each $f_i$ has degree $s$. If $e_i\in K_0$ is the corresponding fixed basis, put

$$
k_B=\sum_{i=1}^n f_i(B)e_i.
\tag{4}
$$

For generic $B$, the full first-compatible space is exactly

$$
\boxed{\ker\Phi_{(B,y)}=\mathbf k z\oplus\mathbf k k_B.}
\tag{5}
$$

Use the polynomial extension of the exact second obstruction from [global-section-second-obstruction.md](global-section-second-obstruction.md). It is linear in $k$ and has degree at most two in $(B,y)$; on both vectors in (5) it is the genuine second obstruction, with the unique actual first corrections. Write its two columns as

$$
C_z(B,y)=\Theta_{(B,y)}(z),
\qquad
C_B(B,y)=\Theta_{(B,y)}(k_B).
\tag{6}
$$

Their degrees are at most two and $s+2$, respectively. The constant and linear terms of the full second equation are not removed.

## The fixed column is primitive

The leading quadratic part of $C_z$ is the actual fixed-source Cartan potential $\mathcal P_z$. Since $z$ is nonzero and invisible, [global-section-cartan-codimension.md](global-section-cartan-codimension.md) gives

$$
\boxed{\operatorname{codim}\{\tau:\mathcal P_z(\tau)=0\}\ge p\ge4.}
\tag{7}
$$

In particular its scalar coordinates have no nonconstant common factor. The same is true of the full polynomial column $C_z$: a common factor of positive degree would have a positive-degree leading part dividing every nonzero quadratic coordinate of $\mathcal P_z$, contradicting (7).

Thus $C_z$ is nonzero and primitive as a polynomial vector. If a generic global line survived in (5), the two columns in (6) would have to be dependent over the rational function field. The $z$ column cannot vanish generically, so there would be a rational function $f$ with

$$
C_B=fC_z.
\tag{8}
$$

Primitivity of $C_z$ over the polynomial UFD forces $f$ to be polynomial: a denominator in reduced form would divide every scalar coordinate of $C_z$. Because at least one coordinate of $C_z$ has degree two, the degree bounds in (6) further give

$$
\boxed{\deg f\le s.}
\tag{9}
$$

This allows a genuinely moving cancellation coefficient; it has not been assumed constant.

## The Pfaffian rank locus

Let

$$
Y=\{B\in\Lambda^2H:\operatorname{rank}B\le2s-2\}
=\{f_1=\cdots=f_n=0\}.
\tag{10}
$$

This is an irreducible cone of codimension three. The rank-$2s-2$ stratum is the single congruence orbit of that rank, and its closure consists of all lower ranks. Its codimension is the number of independent entries of a skew form on the three-dimensional kernel, namely $\binom32=3$. Equivalently, choose the kernel three-plane and then a nondegenerate alternating form on the even-dimensional quotient to obtain the same dimension.

On $Y\times\mathcal E'$, equation (4) gives $k_B=0$, hence (8) gives

$$
fC_z=0.
\tag{11}
$$

The vector $C_z$ is not identically zero on this irreducible variety. Otherwise, because $Y\times\mathcal E'$ is a cone, its leading homogeneous part $\mathcal P_z$ would also vanish there. Its zero locus would then contain a codimension-three subvariety, contrary to (7).

Therefore (11) and irreducibility imply

$$
\boxed{f|_{Y\times\mathcal E'}=0.}
\tag{12}
$$

Only this set-theoretic rank variety and its low-degree vanishing space are needed. No unproved primality assertion for a chosen list of matrix minors is used.

## An elementary low-degree Pfaffian lemma

**Lemma.** A polynomial of total degree at most $s$ on $\Lambda^2H\oplus\mathcal E'$ which vanishes on $Y\times\mathcal E'$ is a constant linear combination of the maximal Pfaffians $f_i(B)$.

**Proof.** First consider a homogeneous polynomial $F$ of degree $d<s$ on $\Lambda^2H$ vanishing on $Y$. A sum of $d$ decomposable bivectors has support dimension at most $2d\le2s-2$ and therefore lies in $Y$. Polarizing $F$ on arbitrary such bivectors shows that its symmetric $d$-linear form vanishes on all decomposable arguments. Decomposable bivectors span $\Lambda^2H$, so $F=0$.

Now take degree $s$. If two of $s$ decomposable arguments share a vector factor, their combined support, together with the other arguments, has dimension at most $2s-1$. The rank of a skew form is even, so every linear combination of these arguments has rank at most $2s-2$ and belongs to $Y$. Polarization therefore makes the symmetric $s$-linear form vanish on every such common-factor pair.

It follows that this form factors through exterior multiplication

$$
\operatorname{Sym}^s(\Lambda^2H)\longrightarrow\Lambda^{2s}H.
\tag{13}
$$

For completeness, its kernel is generated by the common-factor relations just used. In a monomial product of bivectors, a repeated basis vector gives an immediate common-factor pair. On a fixed set of $2s$ distinct basis vectors, the remaining products are perfect matchings. Exchanging two edges is the polarized common-factor relation obtained from $((e_i+e_k)\wedge e_j)((e_i+e_k)\wedge e_l)$. Such exchanges connect all perfect matchings, with the signs of exterior multiplication. The quotient thus has one dimension for each $2s$-element basis set, which is exactly (13).

Consequently $F$ is a linear functional of $B^s$, namely a constant linear combination of the $f_i$. The cone property separates homogeneous degrees, so the same conclusion holds for polynomials of degree at most $s$.

Finally expand a polynomial on $\Lambda^2H\oplus\mathcal E'$ in monomials of the extra variables. Each coefficient vanishes on $Y$. A coefficient of a positive-degree extra monomial has degree strictly less than $s$ in $B$, hence is zero by the first paragraph. Only the degree-$s$ polynomial in $B$ remains, and it is the stated Pfaffian combination. $\square$

Equations (9) and (12) now give constants $c_i$ such that

$$
\boxed{f(B,y)=\sum_i c_i f_i(B).}
\tag{14}
$$

## The cancellation descends to a fixed source subspace

Define a new fixed complement to the invisible line by

$$
K'=\operatorname{span}\{e_i-c_i z:1\le i\le p+1\}\subset K.
\tag{15}
$$

Projection by $\lambda$ identifies it with $\Lambda^pH$, so $\dim K'=p+1$. Equations (4), (8), and (14) show that

$$
k_B-fz=\sum_i f_i(B)(e_i-c_i z)
\tag{16}
$$

belongs to this same fixed subspace for every omitted tuple and satisfies the full second equation generically. Its first equation also vanishes because both terms lie in (5).

The restricted first family on $K'$ is the full beta odd skew family with generic one-dimensional kernel (16). Its actual response is still (2), its quotient representative and joint-column map are unchanged, and it has a generic global kernel by construction. This is precisely the configuration excluded by the completed sequence

* [boundary Cartan factorization](global-section-boundary-cartan.md),
* [actual carrier gauge](global-section-carrier-gauge.md), and
* [rank-one derivation-family exclusion](global-section-rank-one-derivation.md).

Those arguments only require a fixed source subspace carrying the full beta response and a generically global first-compatible line. They do not require that subspace to equal the entire $K_1$. All source corrections, carrier tests, and derivation incidence statements remain the same actual ones on restriction to $K'$.

The resulting contradiction proves the theorem.

## Scope

The mechanism excludes cancellation between one fixed invisible line and the moving full beta Pfaffian line. Collective nonvanishing of the fixed column would not suffice: the proof uses its actual zero-locus codimension $p>3$, the codimension-three Pfaffian rank locus, and the degree bound from primitivity.

The constant first term was absorbed by an actual affine translation, while every lower-degree second term remained in (6)--(8). The conclusion is therefore about the full Cartan extension equation, not merely its leading homogeneous symbol.

This does not settle a proper compressed beta block whose polynomial lift has a larger degree, or a different response classification at higher line-kernel dimension. No unrestricted RC conclusion is claimed.
