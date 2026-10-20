# Coupled shadow route

Date: 2026-10-20.

This route concerns the actual coupled-cubic family at \((n,q)=(35,11)\). It gives two positive results. First, a generic cubic on nine or ten variables generates no decomposable five-form. Consequently the entire degree-fifteen part of the third ideal power contains no decomposable form. Second, an explicit multiplier multidegree proves the three-generator injection needed for the remaining nine-variable degree-three cohomology summand in the associated graded construction.

The second result uses genuine exterior multiplication and quotient maps. It does not assume multiplicativity of the minimum rank of tensor products of matrix spaces.

## Local five-form avoidance

Let \(U\) have dimension \(n=9\) or \(10\). There is a nonempty open of cubics \(a\in\Lambda^3U\) for which

\[
a\Lambda^2U
\cap \{\text{nonzero decomposable five-forms}\}
=\varnothing .
\tag{1}
\]

To prove this, consider a relation

\[
a\gamma=\delta\ne0,
\qquad
\gamma\in\Lambda^2U,\quad
\delta\text{ decomposable of degree five}.
\]

Stratify \(\gamma\) by its skew rank \(2r\). The projective rank-\(2r\) stratum has dimension

\[
d_{n,r}=r(2n-2r-1)-1.
\]

For fixed \(\gamma\), let \(\rho_{n,r}\) be the rank of multiplication

\[
\gamma:\Lambda^3U\longrightarrow\Lambda^5U.
\]

The affine preimage of any target in its image has dimension \(\binom n3-\rho_{n,r}\). The affine cone of decomposable five-forms has dimension \(5(n-5)+1\). Thus the bad cubic image has dimension at most

\[
\binom n3-\rho_{n,r}
+d_{n,r}+5(n-5)+1.
\tag{2}
\]

For \(r=1\), improve the last term: every decomposable \(\delta\) divisible by \(\gamma\) has a five-plane containing its fixed two-plane. Such targets form an affine cone of dimension \(3(n-5)+1\).

The ranks \(\rho_{n,r}\) follow by splitting off the \(2r\)-dimensional symplectic support and using its elementary exterior Lefschetz decomposition:

\[
\rho_{n,r}
=\sum_{j=0}^3
\binom{n-2r}{3-j}
\cdot\min\left\{\binom{2r}{j},\binom{2r}{j+2}\right\}.
\tag{3}
\]

Here an out-of-range binomial coefficient is zero.

The resulting dimensions are:

| \(n\) | \(2r\) | \(\rho_{n,r}\) | Bound on bad cubic dimension | \(\dim\Lambda^3U\) |
| ---: | ---: | ---: | ---: | ---: |
| 9 | 2 | 35 | 76 | 84 |
| 9 | 4 | 55 | 75 | 84 |
| 9 | 6 | 70 | 67 | 84 |
| 9 | 8 | 84 | 56 | 84 |
| 10 | 2 | 56 | 96 | 120 |
| 10 | 4 | 86 | 89 | 120 |
| 10 | 6 | 106 | 78 | 120 |
| 10 | 8 | 120 | 69 | 120 |
| 10 | 10 | 120 | 70 | 120 |

Every bound is strictly smaller than the cubic coefficient dimension. The finite union therefore has nondense closure, proving (1).

For later use, generic cubics on \(n=7,9,10\) also generate no decomposable four-form. Indeed, \(av\) decomposable with \(v\ne0\) implies that the projected cubic on \(U/\langle v\rangle\) is decomposable. The bad incidence has dimension at most

\[
(n-1)+\binom{n-1}{2}+3(n-4)+1
<\binom n3.
\tag{4}
\]

At \(n=7\) the left side is \(31<35\); the other two inequalities are stronger. The cubics themselves can simultaneously be chosen nondecomposable.

## Consequence for the full third ideal power

Fix cubics \(a_i\) on blocks of dimensions \(7,9,9,10\), in the nonempty opens above and in the accepted local rank opens. Put \(J=(a_1,a_2,a_3,a_4)\).

Every nonzero decomposable element of \(J^3\) has degree at least \(17\). In particular,

\[
(J^3)^{15}
\cap\{\text{nonzero decomposable forms}\}
=\varnothing.
\tag{5}
\]

Here is the block argument, including the tensor issue. Degenerate a hypothetical decomposable element by independent scalar actions on the four blocks, taking a projective limit that is homogeneous in all four block degrees. Decomposability is preserved under this limit. Its supporting subspace is invariant under the block torus and therefore splits across the four blocks. Thus the limit is a pure tensor of local decomposable forms.

In a fixed multidegree, \(J^3\) is the sum of the tensor subspaces having an ideal factor \(a_i\Lambda U_i\) in at least three positions. A pure tensor belongs to this sum only if at least three of its local factors belong to their respective ideals. To see this, choose in each local degree any vector-space complement to the ideal and expand the tensor accordingly. If fewer than three factors belong to the ideal, selecting the nonzero complementary component of every other factor leaves a nonzero summand outside that sum.

By (1) and (4), the least possible degrees of decomposable local ideal elements are at least

\[
5,\quad6,\quad6,\quad6.
\]

The sum of the three smallest is \(17\), proving (5).

Consequently, for every \(\alpha\in(J^2)^{12}\), every nonzero linear combination of the fifteen-forms \(a_i\alpha\) is nondecomposable. This extends the earlier singleton-socle avoidance to the full action space. The corresponding general nonsimple multiplier bound is \(189{,}618\); by itself it still does not control the entire \(9{,}010{,}001\)-dimensional second ideal layer.

## A fixed-multidegree multiplier theorem

Use only the blocks of dimensions \(7,9,10\), and write

\[
G_i=\Lambda U_i/\operatorname{Ann}(a_i),
\qquad
G=G_7\otimes G_9\otimes G_{10}.
\]

These are actual graded Frobenius algebras, with local socle degrees \(4,6,7\). Their Hilbert vectors are

\[
\begin{aligned}
\operatorname{Hilb}G_7&=(1,7,21,7,1),\\
\operatorname{Hilb}G_9&=(1,9,36,80,36,9,1),\\
\operatorname{Hilb}G_{10}&=(1,10,45,119,119,45,10,1).
\end{aligned}
\tag{6}
\]

**Theorem.** On a nonempty open of triples

\[
(b_1,b_2,b_3)\in
\left(G_7^1\otimes G_9^3\otimes G_{10}^4\right)^3,
\tag{7}
\]

the actual map

\[
(G^3)^{\oplus3}\longrightarrow G^{11},
\qquad
(\gamma_1,\gamma_2,\gamma_3)
\longmapsto
b_1\gamma_1+b_2\gamma_2+b_3\gamma_3
\tag{8}
\]

is injective.

Every multiplier in (7) has total exterior degree eight. The coefficient space in (7) is a quotient of the actual exterior coefficient space
\((\Lambda^1U_7\otimes\Lambda^3U_9\otimes\Lambda^4U_{10})^3\);
thus the conclusion lifts to genuine eight-forms.

The chosen multiplier multidegree is

\[
s=(1,3,4).
\]

Each source multidegree \(k=(k_7,k_9,k_{10})\), \(|k|=3\), maps to the distinct target multidegree \(k+s\). It suffices to prove injection in each of the ten separate source multidegrees using the same generic triple of actual multipliers.

For nonzero \(\gamma\in G_k\), let \(\rho_k(\gamma)\) be the rank of

\[
G_s\longrightarrow G_{k+s},
\qquad b\longmapsto\gamma b.
\]

The following uniform bounds will be proved below.

| \(k\) | \(\dim G_k\) | Lower bound for \(\rho_k(\gamma)\) | \(3\dim G_k\) |
| --- | ---: | ---: | ---: |
| \((3,0,0)\) | 7 | 9,520 | 21 |
| \((0,3,0)\) | 80 | 833 | 240 |
| \((0,0,3)\) | 119 | 560 | 357 |
| \((2,1,0)\) | 189 | 5,712 | 567 |
| \((1,2,0)\) | 252 | 4,284 | 756 |
| \((2,0,1)\) | 210 | 5,600 | 630 |
| \((1,0,2)\) | 315 | 3,840 | 945 |
| \((0,2,1)\) | 360 | 1,470 | 1,080 |
| \((0,1,2)\) | 405 | 1,344 | 1,215 |
| \((1,1,1)\) | 630 | 2,688 | 1,890 |

For a nonzero source triple, vary only the multiplier corresponding to one nonzero component. Its coefficient-evaluation rank is at least the displayed bound. The projective source-triple space has dimension \(3\dim G_k-1\), strictly smaller than that bound. Incidence therefore gives a nonempty injection open for each \(k\). The ten opens lie in the same irreducible coefficient space (7), so their intersection is nonempty. Distinct target multidegrees then prove (8).

## Local action and compression

Let

\[
K_9=\operatorname{Ann}(a_9)^3,\qquad
K_{10}=\operatorname{Ann}(a_{10})^3.
\]

The accepted local ranks give \(\dim K_9=4\) and \(K_{10}=\mathbb C a_{10}\). In degrees one and two, the three algebras \(G_i\) agree with their full exterior algebras.

For a nonzero vector \(v\), Frobenius duality identifies the relevant vector actions with

\[
\begin{aligned}
v:G_9^2&\longrightarrow G_9^3,
&\operatorname{rank}&\ge\binom82-4=24,\\
v:G_{10}^2&\longrightarrow G_{10}^3,
&\operatorname{rank}&\ge\binom92-1=35.
\end{aligned}
\tag{9}
\]

These bounds follow from ordinary exterior vector multiplication followed by the indicated quotient.

For nonzero \(\theta\in G_9^2=\Lambda^2U_9\), (1) implies that the nonzero five-form \(a_9\theta\) is nonsimple. A nonsimple five-form has at most three independent linear factors: four factors would leave a linear residual factor and make the form decomposable. Hence

\[
\operatorname{rank}
\left(\theta:G_9^1\to G_9^3\right)
=9-\dim\ker\left(v\mapsto va_9\theta\right)
\ge6.
\tag{10}
\]

For nonzero \(\theta\in G_{10}^2\),

\[
\operatorname{rank}
\left(\theta:G_{10}^1\to G_{10}^3\right)\ge8.
\tag{11}
\]

Indeed, ordinary multiplication \(\theta:U_{10}\to\Lambda^3U_{10}\) has rank at least \(8\). Each nonzero element of its image has a linear factor, whereas \(a_{10}\) has none, by its degree-one injection. Quotienting by \(\mathbb C a_{10}\) therefore loses no rank.

Two elementary compressions retain these local actions inside an arbitrary entangled coefficient tensor.

* For ordinary vector multiplication \(U\to\Lambda^2U\), choose a nonzero coefficient slice along a basis vector \(e_1\). Restrict the multiplier input to \(H=\langle e_2,\ldots,e_n\rangle\), and project the output to \(e_1\wedge H\). Every other coefficient slice vanishes in this projection. The resulting map is \(n-1\) diagonal copies of the chosen slice. In the seven-variable factor this gives six copies.
* For vector multiplication \(\Lambda^2U\to\Lambda^3U/K\), restrict the input to \(\Lambda^2H\) and project the output to \(e_1\wedge\Lambda^2H\), followed by its quotient by the projection of \(K\). The resulting map has at least
  \(\binom{n-1}{2}-\dim K\)
  diagonal copies of the chosen coefficient slice. This gives \(24\) copies in dimension nine and \(35\) in dimension ten.

The second projection is well-defined on the quotient because its target also quotients the projected subspace \(K\). It does not discard the incoming quotient correction.

There is also a skew compression in the seven-variable factor. Multiplication by a two-form from \(G_7^1\) to \(G_7^3\), after Frobenius duality, is an alternating \(7\)-by-\(7\) matrix. This coefficient map is injective: if a two-form annihilates \(G_7^1\), it annihilates \(G_7^2\), which contradicts the perfect degree-two pairing. An arbitrary nonzero tensor using this coefficient space therefore has a nonzero off-diagonal block \(M\); its corresponding two-by-two principal block is

\[
\begin{pmatrix}0&M\\-M&0\end{pmatrix}.
\tag{12}
\]

Its rank is \(2\operatorname{rank}M\).

## Derivation of the ten bounds

The three pure source degrees use the nonzero Frobenius pairing in their active factor and identity maps in the other two factors:

\[
80\cdot119=9520,\qquad
7\cdot119=833,\qquad
7\cdot80=560.
\]

For \((2,1,0)\) and \((2,0,1)\), apply the skew compression (12), then (9), and retain the inactive identity factor:

\[
2\cdot24\cdot119=5712,\qquad
2\cdot35\cdot80=5600.
\]

For \((1,2,0)\) and \((1,0,2)\), the ordinary seven-variable vector compression gives six copies. Equations (10) and (11), with Frobenius duality on the active second factor, give

\[
6\cdot6\cdot119=4284,\qquad
6\cdot8\cdot80=3840.
\]

For \((0,2,1)\), transpose the two active factors. Their map has source \(G_9^1\otimes G_{10}^2\) and target \(G_9^3\otimes G_{10}^3\). The ten-variable vector compression gives \(35\) copies of one nonzero nine-variable quadratic coefficient. Equation (10) and the inactive seven-variable factor give

\[
7\cdot35\cdot6=1470.
\]

For \((0,1,2)\), the analogous nine-variable vector compression gives \(24\) copies of a nonzero ten-variable quadratic coefficient. Equation (11) gives

\[
7\cdot24\cdot8=1344.
\]

Finally consider \((1,1,1)\). The seven-variable vector compression gives six copies of the multiplication map for one nonzero

\[
T\in U_9\otimes U_{10}.
\]

After transposing the other factors, this map is

\[
G_9^2\otimes G_{10}^2
\longrightarrow G_9^3\otimes G_{10}^3.
\tag{13}
\]

Before taking the target quotient, multiplication by \(T\) is the ordinary map

\[
\Lambda^2U_9\otimes\Lambda^2U_{10}
\longrightarrow
\Lambda^3U_9\otimes\Lambda^3U_{10}.
\]

Every nonzero bilinear tensor has a rank-one tensor in its projective \(GL(U_9)\times GL(U_{10})\)-orbit closure. Equivariance and rank semicontinuity therefore bound the ordinary rank below by

\[
\binom82\binom92=28\cdot36=1008.
\]

The kernel of the target quotient in (13) has dimension

\[
\dim\left(
K_9\otimes\Lambda^3U_{10}
+\Lambda^3U_9\otimes K_{10}\right)
=4\cdot120+84\cdot1-4=560.
\]

Thus (13) has rank at least \(448\), and the seven-variable compression yields

\[
6\cdot448=2688.
\]

This completes every bound in the table.

## Application and scope

The degree-three cohomology of a nine-variable cubic is a three-dimensional trivial module for its cubic multiplication. On the complementary \(7+9+10\) blocks, theorem (8) supplies the previously missing three-multiplier injection. Its coefficient multidegree is zero in the cohomology block, so it acts there as the identity. This closes that specific associated graded summand with actual coefficients.

The [graded torsion note](coupled-cubic-graded-torsion.md) assembles the corresponding coefficient opens with the other one-cohomology summands and retains the actual filtration. The separate [multiactive note](coupled-cubic-multiactive.md) obtains the same missing injection from a stronger uniform full-degree action bound. The present result additionally supplies the explicit restricted coefficient family (7).

The remaining all-free second-layer block and the full wall quotient remain unresolved. Neither the restricted multiplier theorem nor the no-decomposable assertion bounds their complete generic nullity by \(112\).
