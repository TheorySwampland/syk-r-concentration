# Linear saturation and the actual Gram residue

Date: 2026-10-27. Author: Lacia research team.

Status: an exact separation of the projection divisor from the forced orthogonal divisor, a sharper scalar annihilator for the full saturation quotient, and a divisorial residue attached to each actual linear saturation vector, awaiting independent review. The Gram cokernel is pure of codimension one, even when the original saturation defect has higher-codimension support. Every surviving linear vector therefore produces a nonzero cyclic hypersurface module in an actual Gram cokernel. The existence of these residue classes is not excluded.

The [unit entry](../ENTRY.md) was reread in full. The Markdown style skill was applied. No finite exterior instance, enumeration, numerical rank calculation, or independent recheck of an unchanged theorem is used.

## Actual image and its reflexive hull

Use odd $q\ge5$, $\dim R=3q-2$, $S=\operatorname{Sym}(R^*)$, and $K=\operatorname{Frac}(S)$. Fix a balanced coefficient $\gamma$ and an actual nonzero $b\in H_\gamma^{q+1}$. Retain

$$
\begin{aligned}
A&=H_\gamma^q,\qquad \widehat B=bA,\qquad r=\dim\widehat B,\\
\mathscr K&=\ker\bigl[S\otimes A\xrightarrow{x}S(1)\otimes H_\gamma^{q+1}\bigr],\\
P&=b\mathscr K,\qquad N=P_K\cap(S\otimes\widehat B),\qquad
h=\operatorname{rank}N,\qquad \det N=S(-a).
\end{aligned}
\tag{1}
$$

The saturation in (1) is with respect to all nonzero polynomials. The actual module $P$ is generated in degree two, $N$ is reflexive, and $N_0=0$. Every $z\in N_1$ has the unique first-colon form $z(x)=xc$ for a constant $c\in\Lambda^{2q}R$.

Set

$$
\overline P=P^{**}\subseteq N,
\qquad i:\overline P\hookrightarrow N.
\tag{2}
$$

The inclusion follows by double-dualizing $P\subset S\otimes\widehat B$. It is generically an isomorphism. Its determinant is a homogeneous polynomial $\sigma$, defined up to a nonzero scalar:

$$
\det\overline P=S(-(a+t)),\qquad
\sigma=\det i\in S_t,\qquad t\ge0.
\tag{3}
$$

More explicitly, for irreducible homogeneous polynomials $f$,

$$
\operatorname{ord}_f\sigma
=\operatorname{length}_{S_{(f)}}(N/P)_{(f)},
\tag{4}
$$

since $P$ and $\overline P$ agree at every height-one prime. Thus $\sigma$ records the divisorial projection defect. The quotient $\overline P/P$, supported in codimension at least two, is retained separately.

## Separation of the two determinants

Let $\beta:\mathscr K\to N$ and $\overline\beta:\mathscr K\to\overline P$ be the actual maps induced by $b$, so $\beta=i\overline\beta$. Full principal self-duality $\alpha:\mathscr K^*\xrightarrow{\sim}\mathscr K(2)$ gives the two actual symmetric maps

$$
\Psi=\beta(2)\alpha\beta^*:N^*\longrightarrow N(2),
\qquad
\overline\Psi=\overline\beta(2)\alpha\overline\beta^*:
\overline P^*\longrightarrow\overline P(2).
\tag{5}
$$

Assume in this section that the Gram map is generically nondegenerate. This is equivalent for the two maps in (5). Their determinants satisfy

$$
\boxed{
\Delta=\sigma^2\overline\Delta,
\qquad
\deg\Delta=2(h-a),
\qquad
\deg\overline\Delta=2(h-a-t).
}
\tag{6}
$$

Indeed, $\Psi=i(2)\overline\Psi i^*$, and each occurrence of the determinant inclusion contributes $\sigma$. The equality is up to a nonzero scalar, fixed by compatible determinant trivializations.

For $0<h<\operatorname{rank}\mathscr K$, principal simplicity forces $\overline\Delta$ to be nonconstant. The [graded splitting argument](actual-principal-simplicity-and-forced-gram-divisor-20261027.md#simplicity-forbids-a-constant-determinant) applies unchanged to the actual map $\overline\beta$: a constant determinant would make $\overline\Psi$ an isomorphism and split off $\overline P$ from $\mathscr K$. Therefore

$$
\boxed{\deg\overline\Delta\ge2,\qquad t\le h-a-1.}
\tag{7}
$$

The projection divisor is thus accompanied by an additional positive orthogonal divisor. This latter divisor remains even when $t=0$.

There is also a stronger all-codimension annihilator than $\Delta$:

$$
\boxed{
\sigma N\subseteq\overline P,
\qquad
\overline\Delta\,\overline P\subseteq P,
\qquad
(\sigma\overline\Delta)N\subseteq P.
}
\tag{8}
$$

For the first inclusion, $\sigma i^{-1}$ is integral at every height-one prime by the adjugate identity. Reflexivity of $\overline P$ makes its values on $N$ regular globally. For the second, apply the same argument to $\overline\Delta\,\overline\Psi^{-1}$ and use the factorization of $\overline\Psi(-2)$ through the actual image $P$. This is precisely the [Gram adjugate certificate](actual-restricted-pencil-torsion-and-gram-discriminant-20261027.md#determinant-obstruction) with $\overline P$ in place of $N$. The third inclusion follows. Its scalar degree is

$$
\boxed{\deg(\sigma\overline\Delta)=2(h-a)-t,}
\tag{9}
$$

removing one projection factor from $\Delta=\sigma^2\overline\Delta$. All inclusions in (8) include the vertex and every higher-codimension defect.

## Purity of the actual Gram cokernel

Define

$$
G=\operatorname{im}\bigl[\overline\Psi(-2):\overline P^*(-2)\to\overline P\bigr]
\subseteq P,
\qquad
\mathcal C=\overline P/G.
\tag{10}
$$

**Proposition.** In the generically nondegenerate branch, $\mathcal C$ is a torsion module whose associated primes all have height one. The same purity assertion holds for $N/\overline P$, if it is nonzero.

The first assertion follows from the exact sequence

$$
0\longrightarrow\overline P^*(-2)
\xrightarrow{\overline\Psi(-2)}\overline P
\longrightarrow\mathcal C\longrightarrow0.
\tag{11}
$$

Both modules on the left are reflexive. At a prime of height at least two, both have depth at least two, so the depth lemma gives $\operatorname{depth}\mathcal C_{\mathfrak p}\ge1$. No such prime can be associated. Generic nondegeneracy makes the cokernel torsion, so its associated primes have height exactly one. Applying the same argument to $0\to\overline P\to N\to N/\overline P\to0$ proves the second assertion.

Consequently a class of $\mathcal C$ vanishes if and only if it vanishes after localization at every height-one prime. This statement concerns the Gram cokernel, not the separate quotient $\overline P/P$; the latter can have support entirely in higher codimension.

The identical argument applies to the full Gram cokernel $N/\operatorname{im}\Psi(-2)$. Its degree-one part is $N_1$, because the image lies in $P$. Thus every nonzero vector of $N_1$ has a genuine divisorial residue in this full Gram cokernel. The following separation identifies which part already appears on the projection divisor.

## A linear vector has a genuine residue

The degree-one saturation space has the exact separation

$$
\boxed{
0\longrightarrow\overline P_1
\longrightarrow N_1
\longrightarrow(N/\overline P)_1
\longrightarrow0,
\qquad
\overline P_1=(\overline P/P)_1.
}
\tag{12}
$$

The last equality uses $P_1=0$. A class with nonzero image in the right-hand term of (12) has a nonzero generic residue on a component of the projection divisor $\sigma$, by purity. The left-hand term is precisely the linear part of the higher-codimension projection defect.

Now let $0\ne z=xc\in\overline P_1$. Since $G\subseteq P$ and $P_1=0$, it defines a nonzero class $[z]\in\mathcal C_1$. Purity gives the following stronger conclusion:

$$
\boxed{
S/(d_z)(-1)\hookrightarrow\mathcal C,
\qquad
1\le\deg d_z\le\deg\overline\Delta,
\qquad d_z\mid\overline\Delta,
}
\tag{13}
$$

for one nonconstant homogeneous polynomial $d_z$, unique up to a nonzero scalar. The generator maps to $[z]$.

To prove (13), localize at a height-one prime $(f)$. The annihilator of $[z]$ over the discrete valuation ring $S_{(f)}$ is a power $(f^{e_f})$. Only finitely many exponents are nonzero, and each is at most the corresponding exponent in $\overline\Delta$, which annihilates $\mathcal C$ by the adjugate identity. Purity detects equality to zero at these localizations, so

$$
\operatorname{Ann}_S([z])
=\bigcap_f\bigl((f^{e_f})S_{(f)}\cap S\bigr)
=\left(\prod_f f^{e_f}\right).
$$

This is $(d_z)$. It is homogeneous and proper because $[z]$ is homogeneous and nonzero. Equation (13) follows. In particular, the cyclic residue has the exact presentation

$$
0\longrightarrow S(-1-\deg d_z)
\xrightarrow{d_z}S(-1)
\longrightarrow S[z]\longrightarrow0,
\tag{14}
$$

where $S[z]$ denotes its image in $\mathcal C$. This is a presentation of the actual cyclic submodule; no Betti-number injection into a resolution of $\mathcal C$ is inferred.

The residue also gives an actual polynomial lift. Regard

$$
\lambda_z=\overline\Psi^{-1}(z)
$$

as a rational functional on $\overline P$, homogeneous of degree $-1$. The polynomial $d_z$ is exactly its minimal denominator in the reflexive lattice $\overline P^*$. It clears every height-one pole, hence all poles by reflexivity. If $e_z=\deg d_z$, then

$$
k_z=\alpha\overline\beta^*(d_z\lambda_z)
\in\mathscr K_{e_z+1},
\qquad
\boxed{b k_z=d_z z.}
\tag{15}
$$

This retains the full actual principal source. A nonzero vector of $\overline P_1$ must therefore have a genuine generic pole on the orthogonal divisor, even though its class in $\overline P/P$ is supported only in codimension at least two.

## Quantitative range and a rank-two endpoint

For odd $q\ge19$ in

$$
q(q-3)+1\le r\le q^2-9,
$$

the preceding [simplicity and Plücker bound](actual-principal-simplicity-and-forced-gram-divisor-20261027.md#the-small-rank-interval) gives $h\le2q-1$, proper principal rank, and $a\ge2$. In the nondegenerate Gram branch, (7)--(9) and (13) imply

$$
\boxed{
t\le2q-4,
\qquad
2\le\deg\overline\Delta\le4q-6-2t,
\qquad
\deg(\sigma\overline\Delta)\le4q-6-t.
}
\tag{16}
$$

If the original Gram discriminant has degree two, equations (6)--(7) force $t=0$. Then the inclusion $\overline P\hookrightarrow N$ has constant determinant and is an isomorphism by reflexivity. Consequently $N/P$ is supported in codimension at least two, and every linear saturation vector belongs to the orthogonal-residue branch (13). A quadratic Gram divisor therefore does not by itself remove the higher-codimension projection defect.

The endpoint $h=2$ can be handled without Gram nondegeneracy when $r>3$. The Plücker bound gives $a\ge2$, and rank-two reflexive duality gives $N^*\cong N(a)$. The actual negative-functional constraint therefore gives

$$
N_{a-1}=(N^*)_{-1}=0.
$$

A nonzero element of $N_1$ multiplied by a nonzero polynomial of degree $a-2$ would contradict this, since $N$ is torsion-free. Hence

$$
\boxed{h=2,\ r>3\quad\Longrightarrow\quad N_1=0.}
\tag{17}
$$

Rank one is already impossible by the same negative-functional constraint. The higher-rank generic-radical branch is not treated by the residue construction.

## Remaining requirement

The new condition attached to $N_1$ is a nonzero divisorial residue class, with the exact cyclic presentation and actual lift (13)--(15). Formula (12) distinguishes projection-divisor residues from higher-codimension saturation vectors that are detected instead by the forced orthogonal divisor. Thus higher-codimension support is neither discarded nor mistaken for a new component of the projection divisor.

No argument here excludes these actual residue modules, bounds their linear space sufficiently for the projected product estimate, or proves Gram nondegeneracy. The improved certificate (8) and degree bounds (16) narrow their support and denominators, but they do not establish the projected $9\rho$ bound or a new RC range.
