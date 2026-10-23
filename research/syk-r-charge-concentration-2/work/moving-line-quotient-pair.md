# Moving-line quotient pair

Date: 2026-10-23. Author: Lacia research team.

Status: a general geometric proof of simultaneous pair selection on every line quotient over $\mathbb C$, using Moishezon's Noether–Lefschetz theorem and the existing odd Kronecker calculation; not independently reviewed. The unit [entry](../ENTRY.md) was read in full. No finite exterior instance, enumeration, or numerical rank calculation was used.

## Statement

Let $\dim W=2n$ with $n\ge4$. There is a nonempty Zariski open of four-dimensional spaces $L\subset\Lambda^2W$ such that their Pfaffian surfaces

$$
S_L=\{[Q]\in\mathbb P(L):\operatorname{Pf}(Q)=0\}
$$

are smooth and, simultaneously for every line $x\subset W$, the closed set

$$
S_{L,x}=\{[Q]\in S_L:x\subset\operatorname{im}(Q:W^*\to W)\}
\tag{1}
$$

is finite. For every such $(L,x)$, there is a two-dimensional $P\subset L$ whose image in $\Lambda^2(W/x)$ is a single Kronecker pencil. One may choose $P$ inside any prescribed three-dimensional subspace of $L$.

In the research range $q=2s+3\ge5$ and $2n=3q-1$, it follows that

$$
\boxed{\quad
\forall x\in\mathbb P(W)\ \exists\,\langle P_x,R_x\rangle\subset L:
H_1(\overline P_x,\overline R_x)_p=0
\quad\text{for every }p<q-1.
\quad}
\tag{2}
$$

Bars mean projection to $W/x$, and $p$ is the coefficient degree of the actual two-generator exterior Koszul complex. In particular, every relation

$$
\overline P_x b=\overline R_x a,
\qquad a,b\in\Lambda^{q-2}(W/x),
$$

has an actual common primitive

$$
a=\overline P_x h,\qquad b=\overline R_x h,
\qquad h\in\Lambda^{q-4}(W/x).
\tag{3}
$$

The open is selected before $x$; the pencil is allowed to depend on $x$. This statement does not assert that every pencil remains exact after every quotient.

## Picard-one witness

Write $\mathcal P\subset\mathbb P(\Lambda^2W)$ for the Pfaffian hypersurface. Its singular locus is the skew-rank locus of corank at least four, which has ambient codimension six. Consequently a general projective four-space $\mathbb P(A)$ avoids that locus and meets the smooth part of $\mathcal P$ transversely. The threefold

$$
T=\mathcal P\cap\mathbb P(A)\subset\mathbb P^4,
\qquad \dim A=5,
$$

is therefore a smooth hypersurface of degree $n$. This argument requires no dominance of Pfaffian threefolds in the space of all degree-$n$ hypersurfaces.

The Lefschetz theorem for a smooth hypersurface of dimension three gives

$$
\operatorname{Pic}(T)=\mathbb Z[\mathcal O_T(1)],
\qquad h^{0,2}(T)=0.
\tag{4}
$$

For a smooth hyperplane section $S\subset T$, adjunction and the hypersurface cohomology sequence give

$$
h^{0,2}(S)=p_g(S)=\binom{n-1}{3}>0.
\tag{5}
$$

Apply Moishezon's theorem to the fixed smooth threefold $T$ and its very ample line bundle $\mathcal O_T(1)$. The theorem states that nonzero evanescent $(0,2)$ cohomology makes $\operatorname{Pic}(T)\to\operatorname{Pic}(S)$ surjective for a very general member. Here (4)–(5) provide precisely that hypothesis. The full Picard-group version, including its meaning of “generic” as outside a countable union of proper subvarieties, is stated in [Lopez–Maclean, *Explicit Noether–Lefschetz for arbitrary threefolds*, pp. 1–2](https://arxiv.org/pdf/math/0507362). That paper attributes it to Moishezon and also cites Voisin's Theorem 15.33.

Thus there exists a smooth hyperplane section with

$$
\operatorname{Pic}(S)=\mathbb Z[\mathcal O_S(1)].
\tag{6}
$$

It is itself a linear Pfaffian surface: if the hyperplane is $\mathbb P(L)\subset\mathbb P(A)$, then $S=S_L$. In particular, this constructs an actual four-space witness for every $n\ge4$. The restriction map in the cited theorem concerns line bundles themselves, so (6) is stronger than an equality of Picard numbers and has no integral-index ambiguity.

## Section zero locus

For the witness in (6), let $i:S\hookrightarrow\mathbb P(L)=\mathbb P^3$. The universal skew matrix has the exact sequence

$$
0\longrightarrow W^*\otimes\mathcal O_{\mathbb P^3}(-1)
\xrightarrow{\ M\ }
W\otimes\mathcal O_{\mathbb P^3}
\longrightarrow i_*E\longrightarrow0.
\tag{7}
$$

The first map is injective because its determinant is the nonzero polynomial $\operatorname{Pf}(M)^2$. Along $S$ the matrix has corank exactly two. Local skew elimination then identifies its cokernel with a rank-two bundle $E$ on $S$. Its fiber is

$$
E_{[Q]}=W/\operatorname{im}Q.
\tag{8}
$$

This is the usual rank-two Pfaffian Ulrich bundle, but only (7) is needed. Since $H^1(\mathbb P^3,\mathcal O(k))=0$ for every $k$, (7) implies

$$
H^0(S,E)=W,
\qquad H^0(S,E(-d))=0\quad(d\ge1).
\tag{9}
$$

A nonzero vector $v\in x$ therefore gives a nonzero section $s_v$ of $E$, and its zero scheme has support exactly (1). If it had a divisorial part $D\ne0$, saturation of the image of $s_v$ would give a nonzero section of $E(-D)$. On a smooth surface this follows by dividing by the divisorial zeros in local trivializations; equivalently, maps into a locally free sheaf extend across the remaining finite subset.

By (6), $\mathcal O_S(D)=\mathcal O_S(d)$ for an integer $d$. Since $D$ is nonzero and effective, $D\cdot H=dn>0$, so $d\ge1$. This contradicts (9). The zero scheme of each nonzero section is therefore zero-dimensional or empty. This proves the simultaneous finiteness of (1) for the witness.

## Open condition

Let $B\subset\operatorname{Gr}(4,\Lambda^2W)$ be the nonempty open on which the Pfaffian surface is smooth. Its universal surface $\mathcal S\to B$ carries the rank-two cokernel bundle $\mathcal E$ from (7). On

$$
\mathcal S\times\mathbb P(W)
$$

the tautological map $\mathcal O_{\mathbb P(W)}(-1)\to\mathcal E$ has a closed zero scheme $\mathcal Z$. Its projection to $B\times\mathbb P(W)$ is proper, with fiber at $(L,x)$ equal to the zero scheme used in (1).

Upper semicontinuity of fiber dimension for this proper map makes

$$
C=\{(L,x):\dim\mathcal Z_{(L,x)}\ge1\}
$$

closed. The projection $B\times\mathbb P(W)\to B$ is also proper, so its image $\pi(C)$ is closed. The desired set

$$
B^{\mathrm{fin}}=B\setminus\pi(C)
\tag{10}
$$

is consequently Zariski open. The witness above belongs to it, proving nonemptiness. The ambient Grassmannian is irreducible, so this open can also be intersected with the other nonempty quadratic-space opens already established in the unit.

Only simultaneous finiteness was promoted to a Zariski-open condition. No openness of Picard rank one is used.

## Quotient pencil

Fix $L\in B^{\mathrm{fin}}$ and a line $x\subset W$. Every nonsingular $Q\in L$ projects to a bivector of rank $2n-2$ on $W/x$. If $[Q]\in S_L$, its support $U=\operatorname{im}Q$ has dimension $2n-2$ and the induced bivector on $U$ is nonsingular. Hence

$$
\operatorname{rank}(Q\bmod x)=
\begin{cases}
2n-4,&x\subset U,\\
2n-2,&x\not\subset U.
\end{cases}
\tag{11}
$$

Thus (1) is exactly the locus of deficient projected rank. Choose a projective line $\ell\subset\mathbb P(L)$ avoiding this finite set. Every member of its projected pencil then has rank $2n-2$ on the odd-dimensional space $W/x$. Such a line can also be chosen in any prescribed projective plane $\mathbb P(U_0)\subset\mathbb P(L)$.

The Jordan–Kronecker theorem now identifies this pencil with a single Kronecker block; see [Kozlov, *Elementary proof of Jordan–Kronecker theorem*, Theorem 1](https://arxiv.org/pdf/1109.5371). Indeed, each singular Kronecker block contributes one to generic corank, so there is exactly one. A nonempty regular block would acquire a kernel at some projective parameter over $\mathbb C$, causing a rank drop, contrary to the constant rank. Thus no regular block occurs and the unique odd block fills $W/x$.

For $2n=3q-1$, the [odd-pencil degeneration](distinct-pencil-koszul-exactness.md#odd-pencil-degeneration) proves that this standard block has $H_1=0$ in every coefficient degree $p<q-1$. It uses actual basis changes and an actual three-block degeneration of exterior complexes. This is also the odd-pencil input in the [regular-pencil theorem](regular-pencil-koszul-exactness.md#return-to-the-exterior-complex); the geometry above supplies its availability for every prescribed quotient line. This gives (2)–(3).

## Source distinction and scope

[Faenzi–Fania, *Skew-symmetric matrices and Palatini scrolls*, Problem 1, p. 9](https://arxiv.org/pdf/0906.1875), asks whether the Picard group of a general linear Pfaffian surface is generated by the hyperplane for degree at least 16. That question was the reason to check the stronger generality claim rather than simply invoke the usual Noether–Lefschetz theorem for arbitrary degree-$n$ surfaces.

The present proof uses a different, explicit route: one smooth Pfaffian threefold, Moishezon's theorem for its complete hyperplane system, one Picard-one surface, and the separate proper-incidence argument (10). Smoothness of that threefold and the full integral Picard conclusion were both checked above. No assertion that the Pfaffian family dominates all degree-$n$ surfaces enters the proof. The historical reason for the formulation of Problem 1 is not identified here, and no distinction in the authors' intended use of “general” is assumed. A question in that paper is not a contrary geometric result or an additional hypothesis on the cited Moishezon theorem.

This closes the moving-line quotient-pair premise over $\mathbb C$. It does not prove the four-column theorem or resolve the remaining actual compatibility equation.
