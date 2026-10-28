# An all-degree carrier graph constraint

Date: 2026-10-28. Status: the star restriction, isolated-pair restriction, and path/cycle description below are proved in every polynomial coefficient degree. They identify the precise limit of the completed critical graph argument. They do not establish an actual second-compound kernel, all-degree vanishing, or a counterexample to generic RC.

The unit [entry](../ENTRY.md) was reread in full. This is a continuation of [critical coefficient exclusion](pfaffian-critical-coefficient-exclusion.md), with every completed note left unchanged. No next-degree enumeration or new body rank calculation is used.

## Setup and graph convention

Let $q=2h+1\ge7$, $\dim U=q$, $\dim W=2q+3$, $T=\Lambda^2W$, and $M=H_\eta(W)$ for full generic eta. Let $P$ be the polynomial ring in the independent actual entries of the alternating matrix $\Omega$. Consider a polynomial section of arbitrary coefficient degree

$$
a\in P\otimes\Lambda^2U\otimes M^{q-1},
\qquad
(\Lambda^2\Omega)a=0\text{ in }P\otimes\Lambda^2U^*\otimes M^{q+3}.
\tag{1}
$$

An entry variable $b_{ij,\alpha}$ is an edge on carrier vertices $i,j$, colored by the two-form basis label $\alpha$. A monomial is a colored multigraph. The two indices of a source component $a_{ij}$ are its source vertices. An isolated vertex is absent from every edge of that monomial.

The completed input supplies two properties, with all eta boundaries retained:

$$
\bigcap_{\xi\in T}\ker(\xi:M^{q+1}\to M^{q+3})=0,
\qquad
\beta^2:M^{q-1}\hookrightarrow M^{q+3}
\tag{2}
$$

for every maximal-rank beta on one full-generic eta open. The first assertion is the extended socle consequence proved explicitly in the critical exclusion note.

We will also use a simple even-size matrix consequence. If $E$ has even dimension and $B$ is the independent alternating two-form matrix on $E$, then

$$
B:P_B\otimes E\otimes M^{q-1}
\hookrightarrow P_B\otimes E^*\otimes M^{q+1}.
\tag{3}
$$

Indeed, specialize $B=J\beta$ with $J$ a constant invertible alternating matrix and beta of maximal rank. The proved one-form multiplier theorem makes beta injective on $M^{q-1}$. Thus a maximal minor of the independent matrix action is a nonzero polynomial. Its source is free over $P_B$, so generic injectivity gives the polynomial injection (3). This is a uniform even-size argument, not an odd-matrix specialization claim.

## Every star-zero coefficient is supported on its missing vertex

Fix a carrier vertex $v$ and grade the polynomial variables by their total degree on the star at $v$. Write $a^{(0)}$ for the star-degree-zero part of $a$. Decompose

$$
U=\mathbb Ce_v\oplus E,
\qquad \dim E=q-1\text{ is even}.
$$

The star-zero part of the matrix is the independent alternating matrix $B$ on $E$. Write the part of $a^{(0)}$ supported on $\Lambda^2E$ as $D=(D_{ik})$.

Inspect (1) in a target component $(v,j)$ at star degree one. Every compound entry in this target row uses at least one star variable. Therefore the star-degree-one equation contains no contribution from a positive-star-degree part of $a$. Terms whose source includes $v$ use two star entries and likewise do not contribute. The coefficient of an arbitrary star variation $\Omega_{vi}=\xi$ is, up to the fixed orientation sign,

$$
\xi\sum_k B_{jk}D_{ik}=0
\quad\text{in }M^{q+3}.
\tag{4}
$$

This holds for every actual $\xi\in T$, and coefficientwise in the remaining independent variables. Joint separation (2) removes xi, giving $BD_i=0$ in $M^{q+1}$ for each row $D_i$. Polynomial even-matrix injection (3) forces $D_i=0$. Consequently

$$
\boxed{a^{(0)}\in e_v\wedge E\otimes P_B\otimes M^{q-1}.}
\tag{5}
$$

This is an all-coefficient-degree statement. In graph language, if a monomial omits vertex $v$, its coefficient can occur only in source components containing $v$.

Coordinate-freely, if the whole label-valued matrix annihilates a fixed line $\ell\subset U$, then the restricted section satisfies

$$
\boxed{a|_{\Omega\ell=0}\in\ell\wedge U\otimes M^{q-1}.}
\tag{6}
$$

The proof applies after any change of carrier basis, so (6) is not a statement about one preferred coordinate star.

## An isolated source pair is excluded in every degree

Fix a two-plane $F\subset U$ and restrict to a block-diagonal coefficient family

$$
\Omega=\beta J_F\oplus B_{U/F},
$$

where $J_F$ is the constant two-dimensional alternating matrix. In the target component $\Lambda^2F^*$, the compound action is simply beta squared applied to the source component $\Lambda^2F$. No other source component can contribute, since there are no cross-block entries. Therefore (1) and (2) give

$$
\boxed{\pi_{\Lambda^2F}a\big|_{\Omega\text{ block diagonal for }F}=0.}
\tag{7}
$$

This remains a polynomial identity in beta and all complement entries: beta squared is injective on the polynomial source because it is injective at generic maximal-rank beta. Thus (7) includes arbitrary powers of the internal pair entry.

In graph language, the coefficient in source component $(v,w)$ vanishes whenever that pair is disconnected from all other carrier vertices. It may have any number of internal parallel $(v,w)$ edges, or no such edge at all.

Combining (5) for two isolated vertices $v,w$ first confines the coefficient to $e_v\wedge e_w$. Equation (7) then kills that last component. Hence

$$
\boxed{
\begin{array}{l}
\text{Every nonzero coefficient graph covers at least }q-1\text{ vertices};\\
\text{if exactly one vertex is omitted, it belongs to the source pair.}
\end{array}}
\tag{8}
$$

In particular the section vanishes on every common-radical locus of dimension at least two. This follows either from (8) in adapted coordinates or from (6)--(7).

These statements keep arbitrary coefficient dependence. They do not restrict the polynomial section to a fixed coefficient degree or replace an eta-exact target by a literal zero form.

## A surviving ambient path and cycle type

The conditions above do not force an arbitrary covariant section to vanish. Choose two coefficient-label directions in $T$ and denote their scalar alternating coefficient matrices by $A$ and $B$. Let $p(A)$ and $p(B)$ be their maximal-Pfaffian null vectors. The nonzero polynomial covariant

$$
\boxed{u(A,B)=p(A)\wedge p(B)}
\tag{9}
$$

has coefficient degree $2h=q-1$ and auxiliary character $\det(U)^2$. Multiplying it by a body class in $M^{q-1}$ supplies an ambient source section of the same physical degree as (1). It is not asserted to satisfy (1).

Its carrier graphs have an exact description. In the component with source vertices $i,j$, a term $p_i(A)p_j(B)$ is the union of an A-colored near-perfect matching missing $i$ and a B-colored near-perfect matching missing $j$. Every other vertex has one edge of each color. Vertex $i$ has only a B edge, and vertex $j$ only an A edge. The resulting multigraph consists of

* one alternating path joining the two source vertices, of even edge length at least two;
* disjoint alternating even cycles on the remaining vertices, including possible doubled edges.

All carrier vertices occur. A spanning path occurs explicitly: take the A matching $(2,3),(4,5),\ldots,(q-1,q)$ and the B matching $(1,2),(3,4),\ldots,(q-2,q-1)$. Their union is the path from $1$ to $q$ through all vertices. Its colored monomial occurs in $p_1(A)p_q(B)$ and cannot cancel against the opposite term, because the unmatched vertices of its two colored matchings are fixed. Thus (9) is nonzero without any parameter rank computation.

The covariant (9) satisfies both all-degree boundary restrictions in every basis:

* If $A$ and $B$ share a radical line $\ell$, each nonzero Pfaffian vector lies in that line, so their wedge is zero. Thus (6) holds.
* If every coefficient matrix is block diagonal for a two-plane $F$, its maximal-Pfaffian vector has no component in $F$: deleting one of the two F indices leaves a zero cross-block row in the remaining even skew matrix. Hence $p(A),p(B)\in U/F$, and the $\Lambda^2F$ component of (9) is zero, as required by (7).

Its factorable restriction also vanishes: if $A$ and $B$ are proportional scalar matrices, their Pfaffian vectors are proportional. Thus a restriction test alone does not remove this later coefficient type. The companion [auxiliary-jet analysis](pfaffian-all-coefficient-type.md) treats its allowed determinant type and the separate coefficient-module generation issue; neither is replaced by this graph description.

There is a useful additional all-degree constraint on label dependence. If a polynomial kernel section is invariant under $\Omega\mapsto\Omega+tD\beta$ for every scalar alternating $D$ and one fixed maximal-rank beta, the $t^2$ coefficient of its full equation is $\beta^2(\Lambda^2D)a=0$. Square injection removes beta squared. The common kernel of all scalar $\Lambda^2D$ is zero: an alternating D supported on any chosen two-plane detects that two-vector component. Consequently

$$
\boxed{
\text{A nonzero polynomial kernel cannot be independent of a maximal-rank label direction.}}
\tag{10}
$$

Here independence means independence of the entire coefficient block $\Lambda^2U^*\otimes\mathbb C\beta$, not just one entry coefficient. More generally, if the section depends only on label functionals whose common annihilator contains a maximal-rank beta, it is zero.

The fixed-two-label section (9) is therefore excluded by the full actual equation. Let $\ell_A,\ell_B\in T^*$ be its two label functionals. Their common kernel contains a maximal-rank two-form beta: it has codimension at most two, whereas the deficient-rank two-form locus on odd-dimensional W has codimension three. Along a variation $\Omega\mapsto\Omega+tD\beta$, neither $A$ nor $B$ changes. If $u(A,B)\otimes x$ for a nonzero body class $x$ were a compound kernel, its $t^2$ equation would be

$$
\beta^2(\Lambda^2D)\bigl(u(A,B)\otimes x\bigr)=0
\qquad\text{for every scalar alternating }D.
$$

By (10), the displayed section would be zero, a contradiction. In particular every section depending on at most two label functionals is excluded in all coefficient degrees. The example passes (6)--(8), but it does not pass all full-family coefficient jets. It is a countermodel to sufficiency of the local graph restrictions, not a proposed surviving section.

## The precise limit of the critical proof

At coefficient degree $h$, the auxiliary source contained one distinguished label. The repeated-carrier path in that component left two unused vertices. Appending their isolated edge twice forced a square-injection equation, after which a missing spectator edge reduced the problem to first-compound injection.

For the path/cycle pattern in (9), every carrier vertex is already present. The only leaves are the two source vertices, and the path between them has at least two edges. There is no isolated source-pair component for (7), and no unused carrier vertex for (5). The critical argument's two exact isolation steps therefore do not apply to these coefficients.

This identifies a genuine remaining graph shape, not a surviving cohomology class. The full independent-entry compound equation has additional coefficients, and the fixed-two-label version is explicitly excluded above. A complete graph proof must control general coefficient tensors with full T support on these open paths and cycles, or prove an appropriate generation statement that reduces them to an already excluded module. Neither conclusion follows from (5)--(8).

The completed all-degree gain is the exact pair of boundary restrictions (6)--(7), and their coefficient consequence (8). They preserve the full eta quotient and all polynomial degrees. Full second-compound vanishing remains unresolved.
