# Six-dimensional symplectic enlargement at the wall

Date: 2026-10-20. Author: Lacia research team. Status: analytic decomposition and obstruction, not independently reviewed. The unit entry was read in full. No multiplication matrix or rank computation is used.

## Result

Let $q\ge3$ be odd, let $t\in\{1,2\}$, and put
$$
p=q+t,\qquad n=3q+2t=2p+q.
$$
Let $V$ have dimension $n$, and let $W$ be a six-dimensional symplectic space with symplectic form $\omega\in\Lambda^2W$. Set
$$
Q=q+2,\qquad N=n+6=3Q+2t,\qquad P=p+2=Q+t.
$$
Consider the entire $\operatorname{Sp}(W)$-invariant coefficient family
$$
C=\alpha+\beta\omega+\gamma\omega^2+\delta\omega^3
\in\Lambda^Q(V\oplus W),
\tag{1}
$$
where the old-space coefficients have respective degrees $q+2,q,q-2,q-4$ and vary independently. A negative-degree coefficient is zero.

At the primary wall $t=1$, every coefficient in (1) satisfies
$$
h_C^P\ge
\begin{cases}
6,&\binom{3q+2}{q}\text{ is even},\\
14,&\binom{3q+2}{q}\text{ is odd and }q\equiv1\pmod4,\\
20,&\binom{3q+2}{q}\text{ is odd and }q\equiv3\pmod4.
\end{cases}
\tag{2}
$$
In particular, this family always has at least six true wall classes. Its raw wall kernel has dimension at least $N$ plus the displayed bound.

At the secondary wall $t=2$, define
$$
\epsilon_2=
\begin{cases}
1,&Q\text{ has two adjacent }1\text{ bits in binary},\\
0,&\text{otherwise},
\end{cases}
\qquad
\epsilon_0=
\left(\binom{N}{P}-\binom N2\right)\bmod2
\in\{0,1\}.
$$
Then every coefficient in (1) satisfies
$$
h_C^P\ge14\epsilon_2+\epsilon_0,\qquad
\dim\ker(d_C:\Lambda^P\to\Lambda^{P+Q})
\ge\binom N2+14\epsilon_2+\epsilon_0.
\tag{3}
$$
Here $\epsilon_0$ is the ordinary alternating-wall parity defect. The factor $14\epsilon_2$ is an additional restriction imposed by the symplectic family.

These statements restrict the construction (1). They are not counterexamples to RC, whose genericity concerns the full coefficient space. The short-string reduction below identifies the remaining pairing problem, but does not establish a wall-kernel upper bound.

## Primitive decomposition

Write $E^r=\Lambda^rV$, with $E^r=0$ outside its usual range. The Lefschetz decomposition of the exterior algebra of $W$ is
$$
\Lambda W
=\bigoplus_{k=0}^3
P_k\otimes\operatorname{span}\{1,\omega,\ldots,\omega^{3-k}\},
\qquad
\dim P_k=\binom6k-\binom6{k-2}.
\tag{4}
$$
Thus the primitive multiplicities for $k=0,1,2,3$ are $1,6,14,14$, and the corresponding strings have lengths $4,3,2,1$. A primitive vector in $P_k$ has degree $k$.

For each $k$, introduce a truncated variable $u$ of degree two and the actual multiplicity complex
$$
\mathcal M_k
=E(V)\otimes\mathbb C[u]/(u^{4-k}),\qquad
D_k=\alpha+\beta u+\gamma u^2+\delta u^3.
\tag{5}
$$
The degree in this notation includes the primitive shift $k$. The coefficients are odd exterior forms, so they anticommute, and $D_k^2=0$. Multiplication by (1) is precisely the direct sum of these complexes with multiplicities $\dim P_k$. In particular, this decomposition retains the physical relation $C^2=0$.

The wall source of $\mathcal M_k$ is
$$
M_k=\bigoplus_{j=0}^{3-k}E^{P-k-2j},
\qquad
d_k=\dim M_k
=\sum_{j=0}^{3-k}\binom n{P-k-2j}.
\tag{6}
$$
The target is naturally dual to $M_k$, with the string index reversed. If a local cycle is written as $\sum_jx_ju^j$, its equations are
$$
\sum_{r=0}^j A_r x_{j-r}=0
\quad(0\le j\le3-k),
\qquad
(A_0,A_1,A_2,A_3)=(\alpha,\beta,\gamma,\delta).
\tag{7}
$$
These are equations in the exterior algebra of the old space, not independent entries of an unrestricted linear map.

## Pairing and incoming image

The primitive top pairing on $P_k$ has symmetry $(-1)^k$. The whole wall pairing has symmetry $(-1)^P$. Consequently the multiplicity wall pairing on $M_k$ has symmetry
$$
(-1)^{P-k}=(-1)^{p-k}.
\tag{8}
$$
More explicitly, its summand between $x_j$ and $y_\ell$ is, up to one harmless common sign,
$$
\operatorname{top}_V\!\left(x_j A_{3-k-j-\ell}y_\ell\right),
\tag{9}
$$
where an unavailable coefficient is zero. Formula (9) follows by moving the old-space factors past the primitive factors; their parity is independent of the string indices.

The incoming total degree is $P-Q=t$. Its multiplicity dimensions are
$$
i_0=\binom nt+\binom n{t-2},\qquad
i_1=\binom n{t-1},\qquad
i_2=\binom n{t-2},\qquad
i_3=0.
\tag{10}
$$
The actual incoming maps have all these ranks simultaneously on a nonempty coefficient open.

To see this directly, choose $\beta$ as a sum of three disjoint $q$-dimensional volume forms. Its multiplication map on $E^2$ is injective. Every degree-two basis monomial misses at least one of the three blocks, and distinct nonzero products cannot cancel: equality of products from different blocks would require a degree-two monomial to contain an entire $q$-block.

Choose $\alpha$ outside $\beta E^2$ and such that $\alpha:E^1\to E^{Q+1}$ is injective. Both requirements are nonempty open conditions in $\alpha$. The latter has a witness given by two disjoint $Q$-dimensional volume forms, since $n\ge2Q$. The former is possible because $\dim E^Q>\dim E^2$.

For $t=2$, the incoming $k=0$ vector consists of $\xi\in E^2$ and a scalar $s$ multiplying $u$. Its coefficient at $u^1$ after multiplication is
$$
\beta\xi+s\alpha.
$$
Vanishing forces $s=0$ and then $\xi=0$. In the $k=1$ string, the leading output is $\alpha v$ for $v\in V$; in the $k=2$ string, it is a scalar multiple of $\alpha$. For $t=1$, the analogous leading outputs are $\alpha v$ and a scalar multiple of $\alpha$. Thus all of (10) are attained. Their weighted sum is
$$
\sum_{k=0}^3(\dim P_k)i_k=\binom Nt.
\tag{11}
$$

## Parity consequence

Whenever $P-k$ is odd, the local wall pairing is alternating. Its incoming image lies in its radical. On the open where the incoming dimension is $i_k$, the pairing descends to an alternating form on a space of dimension $d_k-i_k$. Therefore its true local cohomology dimension is at least
$$
\varepsilon_k=(d_k-i_k)\bmod2\in\{0,1\}.
\tag{12}
$$
Multiplying by $\dim P_k$ gives the contribution to the full cohomology.

The bounds extend from that open to every coefficient in (1). Both cohomology dimension and raw kernel dimension are upper semicontinuous: the former is source dimension minus the ranks of the outgoing and incoming maps. Their generic values are their minima. In particular, generic incoming dimensions have not been silently subtracted from a possibly smaller special incoming image.

For $t=1$, exactly $k=1,3$ have alternating multiplicity pairings. Hence
$$
h_C^P\ge6\varepsilon_1+14\varepsilon_3,
\tag{13}
$$
where
$$
\begin{aligned}
\varepsilon_3
&=\binom{3q+2}{q}\bmod2,\\
\varepsilon_1
&=\left(
\binom{3q+2}{q+2}
+\binom{3q+2}{q}
+\binom{3q+2}{q-2}-1
\right)\bmod2.
\end{aligned}
\tag{14}
$$
For $t=2$, exactly $k=0,2$ have alternating multiplicity pairings, giving $h_C^P\ge\varepsilon_0+14\varepsilon_2$.

## Primary parity simplification

Put $a=\binom{3q+2}{q}\bmod2$. The elementary binary criterion
$$
\binom xy\text{ odd}
\quad\Longleftrightarrow\quad
y\mathbin{\&}(x-y)=0
\tag{15}
$$
follows by expanding $(1+z)^x$ over $\mathbb F_2$.

For every odd $q$, the binomial coefficient $\binom{3q+2}{q+2}$ is even. Indeed, if the trailing run of $1$ bits in $q$ has length $r\ge1$, then both $q+2$ and $2q$ have bit $r$ equal to one. Thus their bitwise intersection is nonzero.

If $q\equiv1\pmod4$, then $q-2$ and $2q+4$ both have bit one equal to one, so $\binom{3q+2}{q-2}$ is even.

If $q\equiv3\pmod4$, subtracting two from $q$ clears its bit one and changes no other bit. Also, adding two to $2q+2$, which is divisible by eight, only sets bit one. Therefore
$$
(q-2)\mathbin{\&}(2q+4)=0
\quad\Longleftrightarrow\quad
q\mathbin{\&}(2q+2)=0,
$$
so $\binom{3q+2}{q-2}$ has parity $a$.

It follows that
$$
\varepsilon_1=
\begin{cases}
1-a,&q\equiv1\pmod4,\\
1,&q\equiv3\pmod4,
\end{cases}
\qquad
\varepsilon_3=a.
\tag{16}
$$
Substitution in (13) proves (2).

## Secondary parity simplification

For $t=2$, the length-two string has
$$
d_2=\binom{3q+4}{q+2}+\binom{3q+4}{q},
\qquad i_2=1.
$$
Pascal's identity over $\mathbb F_2$ gives
$$
d_2\equiv\binom{3q+6}{q+2}
=\binom{3Q}{Q}\pmod2.
\tag{17}
$$
By (15), this is odd exactly when $Q\mathbin{\&}(2Q)=0$, meaning that $Q$ has no adjacent $1$ bits. This proves the formula for $\epsilon_2$ in (3).

For the length-four string,
$$
d_0=\sum_{j=0}^3\binom n{P-2j}.
$$
Over $\mathbb F_2$, one has
$$
1+z^2+z^4+z^6=(1+z)^6.
$$
Thus $d_0\equiv\binom{n+6}{P}=\binom NP\pmod2$. Moreover,
$$
i_0=\binom n2+1\equiv\binom{n+6}{2}=\binom N2\pmod2.
$$
This identifies $\varepsilon_0$ with the ordinary full-wall parity term $\epsilon_0$ and proves (3).

## Short-string reduction

The length-one primitive sector is independent of $\beta,\gamma,\delta$. Exactly,
$$
H^P(\mathcal M_3)=H_\alpha^{p-1}.
\tag{18}
$$
There is no incoming term here, since $(p-1)-Q=t-3<0$. Therefore, for every actual coefficient,
$$
h_C^P\ge14\,h_\alpha^{p-1}.
\tag{19}
$$
Any successful enlargement must control this endpoint for a degree-$Q$ form on the old space.

There is also an exact conditional reduction of the length-two sector. Suppose
$$
\alpha:E^{p-2}\longrightarrow E^{p+Q-2}
\quad\text{is injective},
\tag{20}
$$
and put $B=H_\alpha^p$. Multiplication by $\beta$ induces a bilinear pairing
$$
b_\beta([x],[y])=\operatorname{top}_V(x\beta y)
\quad\text{on }B.
\tag{21}
$$
This is well-defined: if one representative changes by an $\alpha$-boundary and the other is an $\alpha$-cycle, anticommutation of $\alpha$ and $\beta$ makes the change vanish.

The two local cycle equations are
$$
\alpha x=0,\qquad \beta x+\alpha y=0,
\qquad x\in E^p,\quad y\in E^{p-2}.
\tag{22}
$$
By (20), $y$ is unique when it exists. It exists precisely when $[\beta x]=0$ in $H_\alpha^{p+Q-2}$. Top-wedge duality identifies that group with $B^*$, and the induced map is (21). Projection to $[x]$ identifies the full local incoming quotient with the kernel of this induced map. Consequently
$$
H^P(\mathcal M_2)\cong\ker(b_\beta:B\longrightarrow B^*).
\tag{23}
$$
This identity includes the true incoming vector $(\alpha,\beta)$ when $t=2$.

Duality and (20) also give
$$
\dim B=\binom np-\binom n{p-2}-\binom n{t-2}.
\tag{24}
$$
The symmetry of (21) is $(-1)^p$, so its alternating parity reproduces the length-two term already found.

Equations (18) and (23) explain a limitation of an induction based only on the old degree-$q$ coefficient $\beta$. The new family still asks for the degree-$Q$ endpoint of $\alpha$ on the growing old space, and for maximal rank of $\beta$ on the actual cohomology of $\alpha$. A bound for the old wall cohomology of $\beta$ alone does not supply either statement.

## Example and scope

For the primary step $q=3\to Q=5$, one has $n=11$, $N=17$, and $P=6$. The length-one source has dimension $\binom{11}{3}=165$, which is odd. The length-three source has dimension
$$
\binom{11}{5}+\binom{11}{3}+\binom{11}{1}
=462+165+11=638,
$$
and its incoming multiplicity is one. Hence
$$
h_C^6\ge20,\qquad \dim\ker d_C|_{\Lambda^6}\ge37.
\tag{25}
$$
This is already a genuine limitation of the full invariant family, including every available coefficient slot. The existing [colored-matching certificate](colored-matching-route.md#finite-certificate) gives raw kernel at most $24$ for an actual unrestricted coefficient at $(N,Q)=(17,5)$. Thus the invariant family cannot attain even that already established upper bound. Intersecting the unrestricted rank open with the incoming-injection open gives generic unrestricted cohomology at most $24-17=7$, whereas the invariant family has at least $20$.

For the primary step $q=9\to Q=11$, one has $(N,P)=(35,12)$. Here $\binom{29}{9}$ is odd and $q\equiv1\pmod4$, so
$$
h_C^{12}\ge14,\qquad \dim\ker d_C|_{\Lambda^{12}}\ge49.
\tag{26}
$$
For the secondary step $q=9\to Q=11$, one has $(N,P)=(37,13)$. The number $11$ has adjacent $1$ bits, and the ordinary full-wall parity term is zero. Thus
$$
h_C^{13}\ge14,\qquad
\dim\ker d_C|_{\Lambda^{13}}\ge\binom{37}{2}+14=680.
\tag{27}
$$
The bounds in (26) and (27) do not by themselves exceed the current sufficient wall allowances. They therefore leave open whether this family can furnish a useful higher-degree witness. What is established here is the exact primitive decomposition, the unavoidable symmetry defects, the generic incoming injection, and the short-string reduction (23). The companion [wall recurrence](six-dimensional-wall-recurrence.md) transfers all four strings to old cohomology with their actual connecting corrections. Attainment of a sufficiently small wall kernel remains unproved.
