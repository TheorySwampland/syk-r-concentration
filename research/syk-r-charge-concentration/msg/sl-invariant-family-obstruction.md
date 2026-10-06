# Obstruction to the determinant invariant family

Date: 2026-10-06. Independent derivation for the proposed critical witness family. Let $A,U$ be complex vector spaces with $\dim A=q$ and $\dim U=3$, where $q\ge3$ is odd, and put $V=A\otimes U$. Every coupling

\[
C\in F:=\det A\otimes\operatorname{Sym}^qU\subset\Lambda^qV
\]

has a large forced annihilator. In particular, no member gives the small endpoint bound $h_C^q\le q+1$, for any congruence class of odd $q$. For $q\ge5$, every member also has $h_C^3>0$, outside the allowed central window. These are obstructions to a special witness family, not to generic RC in the full coefficient space.

## Elementary annihilator

The inclusion of $F$ is the polarization of

\[
(a_1\wedge\cdots\wedge a_q)\otimes u^q
\longmapsto
(a_1\otimes u)\wedge\cdots\wedge(a_q\otimes u).
\tag{1}
\]

Pure powers span $\operatorname{Sym}^qU$. Fix $0\ne a\in A$ and extend it to a basis of $A$. Every pure-power image in (1) contains a factor in $a\otimes U$. Consequently the projection of $C$ to $\Lambda^q((A/\langle a\rangle)\otimes U)$ vanishes, or equivalently

\[
C\in(a\otimes U)\wedge\Lambda^{q-1}V.
\]

Fix a basis $u_1,u_2,u_3$ of $U$. It follows that

\[
t(a):=(a\otimes u_1)\wedge(a\otimes u_2)\wedge(a\otimes u_3)
\quad\text{satisfies}\quad C\wedge t(a)=0.
\tag{2}
\]

The span $T$ of all $t(a)$ is naturally $\operatorname{Sym}^3A\otimes\det U$. This assertion requires no representation decomposition: in the direct-sum decomposition $V=\bigoplus_{j=1}^3(A\otimes u_j)$, the component with one vector from each summand is $A^{\otimes3}$, and $t(a)$ corresponds to $a^{\otimes3}$. Thus

\[
\dim T=\binom{q+2}{3},\qquad T\subset\ker d_C|_{\Lambda^3V}.
\tag{3}
\]

For $q\ge5$ there are no incoming degree-three boundaries, so $h_C^3\ge\binom{q+2}{3}$. Since the closed window at $N=3q$ starts at degree $q$, this proves failure of GCW for every member of $F$. Degree three has nonzero index for $q\ge5$, so these individual couplings also fail the pointwise RC profile.

An elementary endpoint bound is already enough to reject the proposed seed. For any fixed $a$, the space

\[
t(a)\wedge\Lambda^{q-3}(V/(a\otimes U))
\]

is well-defined, lies in $\ker d_C|_{\Lambda^qV}$, and has dimension $\binom{3q-3}{q-3}$. In a basis beginning with $a$, its members have row degree three in $a\otimes U$, whereas $C$ has row degree one there. Hence it misses the incoming boundary line $\mathbb CC$, and

\[
h_C^q\ge\binom{3q-3}{q-3}\qquad(q\ge5).
\tag{4}
\]

The right side is at least $\binom{3q-3}{2}>q+1$: here $2\le q-3<(3q-3)/2$, and binomial coefficients increase up to the middle. This proof by itself excludes every odd $q\ge5$.

## Determinant shift

The proposed representation-theoretic argument is also valid. The exterior Cauchy decomposition is

\[
\Lambda^p(A\otimes U)
=\bigoplus_{\substack{\lambda\vdash p\\\ell(\lambda)\le q,\ \lambda_1\le3}}
S_\lambda A\otimes S_{\lambda'}U.
\tag{5}
\]

For completeness, (5) follows by taking the sign isotypic component in $A^{\otimes p}\otimes U^{\otimes p}$ under simultaneous permutations. Schur–Weyl decomposition gives the multiplicity
$\operatorname{Hom}_{\mathfrak S_p}(\mathrm{sgn},M_\lambda\otimes M_\mu)$, equal to one for $\mu=\lambda'$ and zero otherwise: tensoring a Specht module with sign transposes its Young diagram. Vanishing when the number of rows exceeds the vector-space dimension gives the displayed restrictions. A primary research source stating this classical exterior decomposition, its multiplicity-one property, and its rectangular partition bound is Dalipi and Felder, with an appendix by Gurenkova, [*Howe duality and dynamical Weyl group*, Section 3](https://arxiv.org/html/2208.13055v3#S3); see also the [published article](https://doi.org/10.1007/s00031-024-09888-7).

For fixed $C\in F$ and $g\in\mathrm{GL}(A)$, one has $gC=(\det g)C$. Thus multiplication by $C$ is a $\mathrm{GL}(A)$ map

\[
\det A\otimes\Lambda^pV\longrightarrow\Lambda^{p+q}V.
\tag{6}
\]

The summand indexed by $\lambda$ in its domain has highest weight
$\lambda+(1^q)$, padding $\lambda$ with zero parts. If $\lambda_1=3$, the shifted first row has length four. No such representation occurs in the target (5), whose first rows have length at most three. Therefore every whole source summand with $\lambda_1=3$ is killed. This argument uses only $\mathrm{GL}(A)$ equivariance; the individual $C$ need not be fixed by $\mathrm{GL}(U)$.

## Explicit endpoint component

Take $p=q$ and $\lambda=(3,1^{q-3})$. Its conjugate is $(q-2,1,1)$, so the killed component is

\[
K_{\mathrm{hook}}
=S_{(3,1^{q-3})}A\otimes
  \bigl(\det U\otimes\operatorname{Sym}^{q-3}U\bigr).
\]

For this hook the hook-content product evaluates explicitly to

\[
\begin{aligned}
\dim S_{(3,1^{q-3})}A
&=\frac q q\frac{q+1}{2}(q+2)
  \prod_{i=2}^{q-2}\frac{q+1-i}{q-1-i}\\
&=\binom{q+2}{2}\binom{q-1}{2}.
\end{aligned}
\]

The empty product at $q=3$ is one. The $U$ factor has dimension $\binom{q-1}{2}$, yielding the exact block dimension

\[
\boxed{\dim K_{\mathrm{hook}}
=\binom{q+2}{2}\binom{q-1}{2}^{\!2}.}
\tag{7}
\]

The boundary line $\mathbb CC$ belongs to the source component with $\lambda=(1^q)$, disjoint from $K_{\mathrm{hook}}$. Therefore $K_{\mathrm{hook}}$ injects into $H_C^q$, and its dimension is a lower bound for $h_C^q$. This remains true for $C=0$, when the incoming image is zero. Values at $q=3,5,7,9$ are respectively $10,756,8100,43120$. Equation (7) is the dimension of a specified forced block, not a claim that it is the whole kernel or the exact cohomology dimension.

Thus the $q\equiv3\pmod4$ branch is excluded just as decisively as the $q\equiv1\pmod4$ branch. A parity argument concerning self-dual isotypic multiplicities can supply extra obstructions, but cannot remove these absent-target components.

## Obstruction after dropping coefficient symmetry

Write $V=U_1\oplus\cdots\oplus U_q$, each $\dim U_i=3$. The larger row-transversal family

\[
C\in U_1\wedge\cdots\wedge U_q\cong U_1\otimes\cdots\otimes U_q
\tag{8}
\]

still fails, even with arbitrary coefficients. Every degree-$q$ exterior basis monomial occupying all three basis vectors of some row $U_i$ annihilates every term of $C$. These monomials are independent and have dimension

\[
D_q=\binom{3q}{q}-[t^q](1+3t+3t^2)^q.
\tag{9}
\]

Their span misses $\mathbb CC$, whose row occupancy is $(1,\ldots,1)$, so $h_C^q\ge D_q$. For $q=5,7,9$, this elementary lower bound is $330,21105,1163568$. The small values in (7) and (9) were evaluated with exact integer binomial arithmetic; no matrix-rank computation is involved.

Any viable enlargement must therefore leave the fixed row-transversal subspace. A necessary first check for an enlarged coupling family is that it has no common degree-three annihilator of the form $\Lambda^3U_i$. For a particular row this means that some permitted coupling has nonzero image in $\Lambda^q(V/U_i)$. Passing this necessary check does not establish injectivity at degree three, much less the endpoint bound.

## General tensor factor

The same mechanism excludes all nontrivial rectangular special-linear tensor-factor invariant families at $N=3q$. Let $q=rk$ be odd, $r\ge3$, $\dim A=r$, $\dim U=3k$, and let $C\in\Lambda^q(A\otimes U)$ be fixed by $\mathrm{SL}(A)$. Then

\[
gC=(\det g)^kC\qquad(g\in\mathrm{GL}(A)).
\tag{10}
\]

Indeed, writing $g=ts$ with $s\in\mathrm{SL}(A)$ gives $gC=t^qC=(t^r)^kC$. This is independent of the chosen $r$th root $t$. Conversely, if $r$ does not divide $q$, the central $r$th roots of unity already exclude nonzero $\mathrm{SL}(A)$ invariants; since $q$ is odd, an admissible nontrivial $r$ is itself odd and at least three.

Fix a line $\langle a\rangle\subset A$ and scale that line while fixing a complement. Equation (10) says precisely that $C$ has degree $k$ in the $3k$-dimensional row $a\otimes U$. Therefore every member of

\[
\Lambda^{2k+1}(a\otimes U)
\]

annihilates $C$, because the product has row degree $3k+1$. This gives

\[
h_C^{2k+1}\ge\binom{3k}{2k+1}>0
\qquad\text{whenever }2k+1<q.
\tag{11}
\]

The inequality holds for every admissible $(r,k)$ except $(3,1)$, which is the already excluded cubic endpoint family. Thus replacing the determinant by a higher determinant power cannot supply a critical GCW witness.

## Sum of structured forms

There is a useful elementary statement independent of group actions. Suppose $C_i$ lies in the exterior ideal generated by $L_i\subset V$, and let $C=\sum_{i=1}^s C_i$. With $S=\sum_i L_i$, one has $C\in(S)$. The nonzero top wedge $\alpha\in\Lambda^{\dim S}S$ satisfies $\alpha\wedge C=0$. Hence, if

\[
\sum_i\dim L_i<q,
\]

the sum has a nonzero lower-degree cohomology class, with no incoming boundary.

Every row-transversal form lies in the ideal generated by any one of its rows. Consequently a sum of $s$ arbitrary linear changes of row-transversal forms still fails lower-degree exactness whenever $3s<q$. This statement holds for every choice of the changes of basis and every coupling coefficient; it does not require generic transversality of the rows. In particular, two such forms fail for every odd $q\ge7$. The necessary number $s\ge\lceil q/3\rceil$ merely avoids this lower-degree obstruction and does not ensure the desired endpoint bound.

There is an additional generic endpoint obstruction when $3s=q$. Write $a_{j,i}$ for the volume of row $i$ in the decomposition for summand $j$. Every product $a_{1,i_1}\wedge\cdots\wedge a_{s,i_s}$ annihilates the whole sum. For a generic choice of the $s$ linear changes of basis, their span has dimension at least $\binom qs$: specialize all changes to the identity, where choosing distinct rows gives $\binom qs$ independent coordinate monomials, and then use the nonvanishing of the corresponding minor. Thus

\[
h_C^q\ge\binom q{q/3}-1\qquad(3s=q)
\]

for generic decompositions and every sum of permitted couplings. This exceeds $q+1$ for odd $q\ge9$ divisible by three. Consequently a generic rotated-sum construction aimed at the small endpoint bound needs $s\ge\lfloor q/3\rfloor+1$ in that range. This is again a necessary condition, not an existence result once the threshold is passed.

## Enlargement without a common low annihilator

A concrete larger family passes the common-annihilator test. Fix the $q$ rows and their coordinate bases. For $0\le m\le q$, let

\[
W_m=\operatorname{span}\{e_T:|T|=q,\ T\text{ meets at least }q-m\text{ rows}\}.
\]

For $0\le d\le2q$, its universal annihilator is exactly

\[
K_d(W_m):=\{\alpha\in\Lambda^dV:\alpha\wedge W_m=0\}
=\operatorname{span}\{e_S:|S|=d,\ S\text{ contains at least }m+1\text{ complete rows}\}.
\tag{12}
\]

To prove (12), fix a coordinate monomial $e_T\in W_m$. The monomials disjoint from $T$ remain distinct after wedging with $e_T$, so no cancellation can make a nonannihilating support universally annihilating. A support $S$ fails to annihilate $W_m$ precisely when its complement contains $q$ coordinates meeting at least $q-m$ rows. Since $d\le2q$, at least $q$ coordinates remain. Such a set exists precisely when at least $q-m$ rows remain nonempty, which is equivalent to $S$ containing at most $m$ complete rows. To see sufficiency, first select one coordinate from $q-m$ available rows, then extend the selection to $q$ coordinates.

It follows that

\[
m=\lfloor q/3\rfloor
\quad\Longrightarrow\quad
K_d(W_m)=0\quad(0\le d\le q),
\tag{13}
\]

because $m+1$ complete rows would require at least $3(m+1)>q$ coordinates. This threshold is sharp within this sequence of families: when $m<\lfloor q/3\rfloor$, the product of $m+1$ row volumes is a nonzero universal annihilator in degree $3(m+1)\le q$.

Equations (12)–(13) only eliminate a kernel shared by every permitted coupling. They do not rule out a nonzero kernel varying with $C$, and therefore give neither an injective low-degree map nor the desired endpoint bound. They specify a genuine enlargement for a further rank investigation after the determinant invariant family and the row-transversal family have been excluded.
