# Actual Tor for a three-form Wick net

Date: 2026-10-27. Author: Lacia research team.

Status: exact reduction of the entire first Wick block for a nonempty class of three-body-form nets, awaiting independent review. The unresolved corank is one graded Tor dimension for the actual exterior specialization. No upper bound for that dimension, new small-corank block, or full critical witness is proved.

The [unit entry](../ENTRY.md) was reread in full for this batch. No finite exterior instance, enumeration, numerical rank certificate, or additional review of a completed result is used. The Markdown style skill was applied.

## Formal net and actual specialization

Let $q=2m+1\ge3$, let $\dim A=q$ and $\dim B=2q$, and put

$$
S=\mathbb C[t_0,t_1,t_2],\qquad \deg t_a=1.
$$

Choose scalar skew matrices $h_0,h_1,h_2$ of size $q$, and write

$$
h(t)=t_0h_0+t_1h_1+t_2h_2.
$$

Let $P(t)$ be its signed maximal-Pfaffian column, whose entries have degree $m$, and assume explicitly that

$$
I=(P_1,\ldots,P_q)\subset S
\quad\text{has height three}.
\tag{1}
$$

Thus the formal matrix has rank $q-1$ away from the origin. This condition is available for every odd $q$, as constructed below.

Now choose arbitrary actual two-forms $\omega_0,\omega_1,\omega_2\in\Lambda^2B$, and set

$$
\beta=h_0\omega_0+h_1\omega_1+h_2\omega_2.
\tag{2}
$$

Define the commutative graded algebra and its $S$-module structure by

$$
R=\bigoplus_{j=0}^{q}\Lambda^{2j}B,
\qquad R_j=\Lambda^{2j}B,
\qquad t_a\cdot u=\omega_a\wedge u.
\tag{3}
$$

Thus one $S$-degree is two physical exterior degrees. The first block in the [critical Wick decomposition](20261027-critical-wick-parity-target.md) is exactly, up to the fixed basis and pairing signs,

$$
M_1(\beta):R_m^{\oplus q}\longrightarrow R_{m+1}^{\oplus q}.
\tag{4}
$$

All entries of this map, its Pfaffian vector, and the $S$-action in (3) use the same three actual body forms.

## Exact corank identity

The grade-three Pfaffian resolution of [Buchsbaum and Eisenbud](https://doi.org/10.2307/2373926), applied under (1), is

$$
0\longrightarrow S(-q)
\xrightarrow{P}
S(-m-1)^{\oplus q}
\xrightarrow{h(t)}
S(-m)^{\oplus q}
\xrightarrow{P^{\mathsf T}}
S\longrightarrow S/I\longrightarrow0.
\tag{5}
$$

Tensor (5) with the actual module (3), and take graded degree $q$. Its four terms become

$$
0\longrightarrow\mathbb C
\xrightarrow{P(\omega)}
R_m^{\oplus q}
\xrightarrow{M_1(\beta)}
R_{m+1}^{\oplus q}
\xrightarrow{P(\omega)^{\mathsf T}}
\mathbb C\longrightarrow0.
\tag{6}
$$

This is a complex, not an asserted exact sequence. Its homology is the corresponding graded Tor of $R$ and $S/I$.

Put

$$
\delta=\dim\mathbb C P(\omega)\in\{0,1\},
\qquad k=\operatorname{corank}M_1(\beta).
$$

Since the image of the first map in (6) has dimension $\delta$, the second homology gives the exact identity

$$
\boxed{\qquad
k=\delta+\dim\operatorname{Tor}_2^S(R,S/I)_q.
\qquad}
\tag{7}
$$

Exterior duality identifies $R_m^*$ with $R_{m+1}$ and makes the two outer maps in (6) adjoint. The middle map is alternating. Thus, from homological degree zero through three, all four homology dimensions of (6) are

$$
\boxed{\qquad
(1-\delta,\ k-\delta,\ k-\delta,\ 1-\delta).
\qquad}
\tag{8}
$$

In particular, when $P(\omega)\ne0$,

$$
\boxed{\qquad
\operatorname{corank}M_1(\beta)
=1+\dim\operatorname{Tor}_2^S(R,S/I)_q
=1+\dim\operatorname{Tor}_1^S(R,S/I)_q.
\qquad}
\tag{9}
$$

The nonzero-Pfaffian condition holds on a nonempty actual body-form open for every formal net satisfying (1). Choose $c\in\mathbb C^3\setminus\{0\}$, choose a symplectic two-form $L$ on $B$, and take $\omega_a=c_aL$. Then $P(\omega)=P(c)L^m\ne0$. Hence the nonvanishing locus is a nonempty open in the irreducible space of triples of two-forms; it also meets the open of linearly independent triples. This specialization proves only nonvanishing of the outer map, not a small middle corank.

The parity-minimal first block would require the Tor dimension in (9) to be zero when $q\binom{2q}{q-1}$ is odd, and one when that dimension is even. Neither assertion is proved here.

## A formal net for every odd order

The hypothesis (1) can be realized uniformly. Let

$$
A=\operatorname{Sym}^{2m}\mathbb C^2,
$$

with its nondegenerate invariant symmetric bilinear form $G$. For the standard basis $v_i=x^{2m-i}y^i$, one may take

$$
G(v_i,v_j)=
\begin{cases}
(-1)^i/\binom{2m}{i},&i+j=2m,\\
0,&i+j\ne2m.
\end{cases}
$$

Let $E=x\partial_y$, $H=x\partial_x-y\partial_y$, and $F=y\partial_x$ act on $A$. The matrices

$$
h(t)=G\,\rho(t_0E+t_1H+t_2F)
\tag{10}
$$

are skew because $G$ is invariant. Every nonzero element of $\mathfrak{sl}_2$ is either semisimple or nilpotent. A nonzero semisimple element is conjugate to a nonzero multiple of $H$, whose action on $A$ has exactly one zero weight. A nonzero nilpotent element is conjugate to $E$, whose action is one Jordan block of size $q$. Thus every nonzero matrix in (10) has rank exactly $q-1$.

Its maximal Pfaffians have no common projective zero in $\mathbb P^2$. Their ideal therefore has radical $(t_0,t_1,t_2)$ and height three, proving (1). This construction supplies the formal resolution (5) for every odd order. The actual forms $\omega_a$ in (2) remain arbitrary; no compatible action on $B$ is imposed.

## Remaining requirement

The formal Pfaffian resolution isolates, but does not remove, the exterior obstruction. The module $R$ is finite-dimensional and nonzero over the positive-dimensional domain $S$, so it is not flat. Positive-degree $S$-elements act nilpotently. Consequently exactness of (5) cannot be transferred to (6) by a formal base-change or genericity claim.

Equation (9) gives a precise entire-block target on the three-form slice: bound the displayed graded Tor for the module defined by the same actual $\omega_a$. An estimate for an unrelated module, independent matrix entries, or a principal quotient with different degree conditions would not establish it. The [two-body-form obstruction](20261027-critical-paired-body-parity.md#two-form-pencil) and the previously recorded principal-quotient exceptions remain valid. No additional rank conclusion is supplied in this note.
