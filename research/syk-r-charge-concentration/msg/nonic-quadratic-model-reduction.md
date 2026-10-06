# A smaller symplectic model for nonic quadratic-power coupling

Date: 2026-10-06. Author: `/root/upstream_map`. Status: analytic source, frozen for a fresh complete review. The parent recognized the smaller symplectic model after the eight-variable extension was proved. The author derived the exact support equivalence and the dimension-34 obstruction; `/root/upstream_map/one_operator_formality` checked the reduction, signs, and parameter-closure argument. These contributors are not fresh reviewers. No numerical rank calculation, coefficient search, input edit, or change to the two earlier frozen sources was made.

## The exact support reduction

Let $D\in\Lambda^9V$ be strong on $\dim V=25$, and let $L\in\Lambda^2V$ have depth three on $H_D$. For an auxiliary space $X$ of dimension $s$, consider the complete polynomial family in this one quadratic:

$$
F=D+L^4\tau_1+L^3\Psi_3+L^2\rho_5+L\sigma_7+\eta_9,
$$

where subscripts give auxiliary exterior degree and a term is zero when its degree exceeds $s$. All coefficients are actual exterior forms on $X$.

Let $W$ have dimension six with a nondegenerate quadratic $\omega$, and define the actual nonic form on $W\oplus X$

$$
\boxed{C'=\omega^3\Psi_3+\omega^2\rho_5+\omega\sigma_7+\eta_9.}
$$

Then the supports of their principal exterior cohomologies satisfy the exact relation

$$
\boxed{\operatorname{supp}H_F
=(9+\operatorname{supp}H_{C'})\ \cup\ (10+\operatorname{supp}H_{C'}).}
\tag{1}
$$

This is a support identity. The dimensions of the two sides are generally not equal.

To prove it, use the one-even-operator formality theorem in `nonic-seed-bridge.md`. Since $L^4H_D=0$, $\tau_1$ disappears from its exact model. The complete list of homogeneous $\mathbb C[t]$ strings for $H_D$, with $|t|=2$, is

$$
R/(t^{4-j})\text{ beginning at }9+j\text{ and at }10+j,
\qquad j=0,1,2,3.
\tag{2}
$$

The respective multiplicities of each paired type are

$$
1{,}562{,}274,\quad1{,}529{,}361,\quad1{,}312{,}335,\quad781{,}380.
\tag{3}
$$

In particular every type occurs. These facts follow from depth, duality, and the strong Hilbert profile, as proved in `nonic-eight-auxiliary-extension.md`.

On $\Lambda W$, ordinary symplectic Lefschetz decomposition gives the strings beginning at degree $j$ with length $4-j$, for $0\le j\le3$. Their primitive multiplicities are

$$
\binom6j-\binom6{j-2}=1,6,14,14,
$$

where a binomial coefficient with negative lower index is zero. Tensoring with one spectator $z$ adds the paired strings beginning at $j+1$. After shifting degree by nine, these are exactly the eight types in (2), each with positive multiplicity.

On a homogeneous string the differential induced by $\eta_9+t\sigma_7+t^2\rho_5+t^3\Psi_3$ depends only on its length and starting degree, up to the constant sign from the starting parity. Shifting by nine changes that common sign but not cohomology. All string types occur positively in both modules; replacing their positive multiplicities therefore changes cohomology dimensions but never its support. This identifies $\operatorname{supp}H_F$ with the degree-nine shift of the support of the complex on $\Lambda W\otimes\Lambda\langle z\rangle\otimes\Lambda X$. Its differential is multiplication by $C'$, which is independent of $z$. Taking the free spectator factor gives (1).

The desired closed GCW for $F$ on dimension $25+s$ is consequently equivalent to the following specific support inclusion for the smaller actual form:

$$
\operatorname{supp}H_{C'}\subseteq
\left[\left\lceil\frac s2\right\rceil-1,\ 7+\left\lfloor\frac s2\right\rfloor\right].
\tag{4}
$$

For even $s$, (4) is precisely the ordinary closed GCW for a nonic form on $s+6$ variables. For odd $s$, it is precisely strongness on that odd-dimensional space. Thus the dimension-33 construction is equivalent to producing the closed GCW in this particular symplectically invariant model on 14 variables. At dimension 35 it would require the closed GCW in the same restricted model on 16 variables. This reduction alone proves neither existence nor nonexistence in those restricted families.

## The full family fails at dimension 34

Take $s=9$. Condition (4) requires strong support $[4,11]$ for $C'$ on 15 variables. Its critical map has source degree three. The pairing

$$
(a,b)\longmapsto\operatorname{vol}_{W\oplus X}(C'\wedge a\wedge b)
\quad\text{on }\Lambda^3(W\oplus X)
$$

is alternating because both source vectors have odd degree. Its dimension $\binom{15}{3}=455$ is odd. It is therefore singular, and no incoming differential can kill the resulting degree-three cycle. Thus no nonic form at all on 15 variables can have that strong support. Equation (1) excludes GCW34 for the displayed family.

A direct string calculation gives a much larger quantitative bound. In each length-four string starting at degree nine, the degree-twelve source is

$$
u\otimes\Lambda^3X\ \oplus\ tu\otimes X.
$$

The only target components that can be nonzero are $t^3u\otimes\Lambda^6X$ and $t^2u\otimes\Lambda^8X$. Up to the overall constant parity sign, the map is

$$
A:(\alpha,y)\longmapsto
\bigl(\Psi_3\alpha+\rho_5y,\ \rho_5\alpha+\sigma_7y\bigr).
\tag{5}
$$

The term $\eta_9$ would have auxiliary degree twelve or ten on these source summands and hence vanishes. The term with $\sigma_7\alpha$ also exceeds auxiliary dimension nine. The term with $t^4$ vanishes in the length-four string.

Both source and target in (5) have dimension

$$
\binom93+9=84+9=93.
$$

The volume pairing identifies the target with the dual of the source. Under that identification, (5) has bilinear form

$$
\begin{aligned}
B((\alpha,y),(\beta,z))
=\operatorname{vol}_X\bigl(
\Psi_3\alpha\beta
+\rho_5y\beta
+\rho_5\alpha z
+\sigma_7yz\bigr).
\end{aligned}
$$

It is alternating: $\alpha^2=y^2=0$, and the two cross terms on the diagonal cancel since $y\alpha=-\alpha y$. In characteristic zero this also proves skew symmetry by polarization. Thus its odd-sized matrix has nonzero kernel. Each of the $1{,}562{,}274$ length-four strings starting in degree nine supplies at least one independent cycle.

There is a second independent parity obstruction. A length-two string beginning at degree eleven has degree-twelve source $u\otimes X$. Its differential is precisely $\sigma_7:X\to\Lambda^8X$, in the target summand $tu\otimes\Lambda^8X$. The higher powers of $t$ vanish in the string, and $\eta_9X$ has auxiliary degree ten and is zero. Under the top pairing on $X_9$, this is another alternating matrix, now of odd size nine. Each of the $1{,}312{,}335$ such strings supplies a further nonzero kernel vector. These are different direct string summands from the length-four contribution. There is no incoming degree-three space in the exact model. Exterior duality in dimension 34 therefore gives

$$
\boxed{h_F^{12}=h_F^{22}\ge1{,}562{,}274+1{,}312{,}335=2{,}874{,}609.}
\tag{6}
$$

This includes arbitrary pure auxiliary $\eta_9$ and arbitrary linear auxiliary $L^4\tau_1$. It is stronger than the singleton obstruction for positive powers alone.

## Closure extends the obstruction to every old coefficient

Although the proof above used a strong depth-three pair, bound (6) holds for every $D\in\Lambda^9V$, every $L\in\Lambda^2V$, and every displayed auxiliary coefficient on $X_9$.

Indeed the full parameter space

$$
\Lambda^9V\times\Lambda^2V\times
\left(X\oplus\Lambda^3X\oplus\Lambda^5X\oplus\Lambda^7X\oplus\Lambda^9X\right)
$$

is irreducible. Strong $D$ form a nonempty open; their cohomology dimensions are constant, so their cohomologies form vector bundles locally. The three depth injections are open rank conditions on the corresponding bundle maps. The accepted strong alphabet and depth bridge supply a pair satisfying them. Hence strong depth-three pairs form a nonempty open, and are dense in the full pair parameter space. Bound (6) holds over this dense open for every auxiliary tuple.

On the other hand, the condition $h_F^{12}\ge2{,}874{,}609$ is closed in the full parameter space. For every actual odd $F$,

$$
h_F^{12}=\binom{34}{12}-\operatorname{rank}d_3(F)-\operatorname{rank}d_{12}(F).
$$

The sum of ranks is the rank of the block-diagonal matrix with blocks $d_3(F)$ and $d_{12}(F)$, whose entries are polynomial in all parameters. Its required upper bound is therefore a closed determinantal condition. A closed condition containing the dense open holds everywhere. The degree-22 equality follows again from actual exterior duality.

The same argument extends the $781{,}380$ singleton bound for the positive-power family in `nonic-eight-auxiliary-extension.md` to arbitrary old $D,L$ at any fixed auxiliary dimension. That separate bound excludes a pure auxiliary nine-form. The stronger dimension-34 bound (6) includes it.

These are restrictions on a specific actual coefficient family, not on all nonic forms on 34 variables. They do not refute generic RC or establish any new complete RC dimension. Introducing independently chosen old coefficients or a different decomposition remains outside this obstruction.

## Frozen dependency

* `msg/nonic-seed-bridge.md`, SHA-256 `fd207ae3738bd8689e733fb288843db4ec14a0b5f6f3b70066a72fab21a41a81`: complete one-even-operator formality theorem and depth-three existence.
* Its complete fresh review `msg/nonic-seed-bridge-review.md`, SHA-256 `077a3493dfa66cfd12862235db7673b1015f5aa296c83285621d1df8f89c1800`.
* `msg/nonic-eight-auxiliary-extension.md`, SHA-256 `ec334ea3983aeac3fa33988aa77ce0b96ff2a422a3b4c5f521a4cdb9c696a8fa`: complete string list, multiplicities, and positive-power singleton bound.

Fresh complete source-bound review is required before promoting the reduction or the dimension-34 bound. This source is independent of any coefficient search at ten auxiliary variables.
