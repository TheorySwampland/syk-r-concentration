# Odd-current square and the central-lift boundary

Status: an exact coefficient argument below excludes a metric-covariant quintic commutator lift of the highest Clifford component of the positive odd-current square. A quintic anticommutator can reach that component, but any exact such lift has normalized Hilbert–Schmidt size at least $c/L$ and cannot have operator norm $o_{\mathbb P}(L^{-1})$. Consequently the usual bounded-energy estimate applied to a globally small anticommutator factor cannot by itself prove the missing $o(L^{-1})$ central square. This is a boundary of a specific algebraic proof route, not an obstruction to the desired eigenstate estimate. The new deduction awaits independent review.

The [entry](../ENTRY.md) was read in full. Use the variance-one quartic Gaussian Hamiltonian

$$
G=M^{-1/2}\sum_{|I|=4}g_I\Gamma_I,
\qquad M=\binom L4,
$$

and the [odd transfer current](odd-transfer-current.md)

$$
V_8=\mathsf P_8\sum_i d_i[G,d_i]
=6\mathsf P_8(R_4G)-2\mathsf P_8G^3,
\qquad R_4=\mathsf P_4G^2.
$$

The current is Hermitian and pure third Gaussian chaos. The remaining positive-current target is

$$
\sup_{|E|\le R}\|\sqrt L\,V_8P_E\|\longrightarrow0,
\qquad\text{equivalently}\qquad
\sup_{|E|\le R}L\|P_EV_8^2P_E\|\longrightarrow0.
\tag{1}
$$

All claims below concern full Clifford operators before parity restriction. A metric-covariant polynomial means an orthogonally covariant polynomial in the four-form coefficients, built by metric contraction and antisymmetrization, with no orientation tensor. Its scalar coefficients may depend on $L$. This class contains the current, number-operator, derivative, and Clifford-projection constructions used in the existing central-lift proofs. The assertions concern polynomial degree at most five for a proposed lift factor; they do not cover arbitrary spectral functions or higher-degree constructions.

## A coefficient with two separate paths

Choose the quartets

$$
\begin{aligned}
A&=\{1,3,4,5\},&B&=\{1,2,6,7\},&C&=\{2,8,9,10\},\\
A'&=\{11,13,14,15\},&B'&=\{11,12,16,17\},&C'&=\{12,18,19,20\}.
\end{aligned}
\tag{2}
$$

The quartet-intersection graph is two disjoint three-vertex paths. Every edge has a different label, every other label occurs once, and there are twenty labels in total. Let

$$
U=\Gamma_A\Gamma_B\Gamma_C,
\qquad U'=\Gamma_{A'}\Gamma_{B'}\Gamma_{C'}.
$$

Both operators have Clifford degree eight. The endpoint quartets commute, while either endpoint anticommutes with its middle quartet. Thus the six ordered products of $A,B,C$ sum to $-2U$. No pair intersects in two labels, so the coefficient of $g_Ag_Bg_C$ in $\mathsf P_8(R_4G)$ is zero. It follows directly that

$$
[g_Ag_Bg_C]V_8=4M^{-3/2}U.
\tag{3}
$$

Among the triples drawn from the six quartets in (2), only the two entire paths can contribute to $V_8$: any other triple has at most one repeated label, whereas a degree-eight output from three quartets requires two contractions. The two degree-eight outputs commute and have disjoint supports. Therefore, for

$$
W_{16}=\mathsf P_{16}\Pi_6(V_8^2),
$$

the coefficient is exactly

$$
\boxed{\quad
[g_Ag_Bg_Cg_{A'}g_{B'}g_{C'}]W_{16}
=32M^{-3}UU'\ne0.
\quad}
\tag{4}
$$

The six Gaussian coordinates are distinct, so extracting this coefficient is unchanged by $\Pi_6$. Equations (3)–(4) are direct Clifford calculations; no asymptotic coefficient fit or numerical diagnostic is used.

## No quintic commutator lift

For every metric-covariant polynomial $C(G)$ of degree at most five,

$$
[g_Ag_Bg_Cg_{A'}g_{B'}g_{C'}]
\mathsf P_{16}\Pi_6[G,C(G)]=0.
\tag{5}
$$

To see this, distinguish the quartet supplied by the outer $G$. For a homogeneous Clifford component of $C$, the commutator with a quartic retains only an odd number of contractions between the outer quartet and that component. On the label pattern (2), the number of such contractions is precisely the graph degree of the distinguished quartet: its repeated labels must disappear, and each of its unique labels must remain in the final output. Hence a nonzero commutator term could only distinguish a leaf of one of the paths. Distinguishing a middle vertex would require two contractions, which cancel in the commutator.

Deleting a leaf from (2) leaves a separate single-edge component and a three-vertex path. The relevant coefficient of the quintic $C$ must contract the three remaining repeated labels and output all other labels. Thus its metric-contraction graph has exactly those two components. A separate single-edge component vanishes after symmetry in its two identical four-form inputs: its exterior factor is

$$
\sum_i(\partial_iG)\wedge(\partial_iG)=0,
\tag{6}
$$

because each derivative is a three-form. More explicitly, in the polarized coefficient the two orders of the endpoint inputs give opposite exterior signs. Every contraction involving distinct canonical labels is forced by its repeated-label pattern, so there is no additional graph that could evade this cancellation. This proves (5).

Consequently

$$
\boxed{\qquad
W_{16}\ne\mathsf P_{16}\Pi_6[G,C(G)]
\quad\text{for every such quintic }C.
\qquad}
\tag{7}
$$

The same witness also excludes a highest-degree Hamiltonian lift $\mathsf P_{16}\Pi_6(G B_{12})$, where $B_{12}$ has Clifford degree twelve and polynomial degree at most five. That product can reach degree sixteen only with zero contractions involving its outer $G$, so its contraction graph has an isolated vertex. The pattern (2) has no isolated vertex.

This last observation must not be generalized to arbitrary Hamiltonian factors: a degree-sixteen quintic factor can interact with the outer quartic through two contractions and does reach (2).

## The anticommutator factor has a fixed size cost

Suppose metric-covariant polynomials $B,C$, each of degree at most five, satisfy an exact lift identity

$$
W_{16}
=\mathsf P_{16}\Pi_6\left(\frac12\{G,B\}+[G,C]\right).
\tag{8}
$$

Then there is an absolute $c>0$, independent of the chosen lift and of sufficiently large $L$, such that

$$
\boxed{\qquad
\mathbb E\,\tau(B^\dagger B)\ge cL^{-2},
\qquad
\|B\|_{L^2(\mathrm{op})}\ge cL^{-1}.
\qquad}
\tag{9}
$$

Indeed, the commutator contributes zero to (4). The anticommutator retains only an even number of outer contractions. The distinguished quartet in (2) must therefore be one of the two middle vertices, with exactly two contractions. Only the Clifford-degree-sixteen component of $B$ contributes. Deleting that middle vertex leaves a three-vertex path and two isolated quartets, on eighteen labels. The corresponding quintic coefficient of $B$ is multiplied by $M^{-1/2}$ when the outer $G$ is restored.

There are only two choices of the middle vertex and two physical orders in the anticommutator. Equation (4) therefore forces at least one such quintic coefficient of $B$ to have magnitude at least $cM^{-5/2}$. Orthogonal covariance transports its magnitude to every injective relabeling of the eighteen-label pattern, with only a possible Clifford sign. There are at least $cL^{18}$ distinct unordered sets of five quartets of this type, after dividing by the fixed finite permutation multiplicity.

Each set uses five different Gaussian coordinates. The corresponding Wick monomials are mutually orthogonal, and their normalized Clifford Hilbert–Schmidt norm is one. The fifth Gaussian chaos alone consequently satisfies

$$
\mathbb E\,\tau\bigl[(\Pi_5B)^\dagger\Pi_5B\bigr]
\ge cL^{18}M^{-5}\ge cL^{-2}.
$$

Gaussian orthogonality and $\|B\|^2\ge\tau(B^\dagger B)$ prove (9). The argument permits dimension-dependent coefficients and lower-chaos corrections in $B$.

The size cost also holds with uniformly positive probability: there are constants $c_0,c_1>0$ such that every lift (8) satisfies

$$
\boxed{\qquad
\mathbb P\{\|B\|\ge c_0/L\}\ge c_1.
\qquad}
\tag{9a}
$$

Here is the dimension-independent moment argument. For any Banach-valued Gaussian polynomial $F$ of degree at most five, each $\Pi_kF$ is a fixed linear combination of six Mehler transforms $T_{t_j}F$, by inversion of a Vandermonde matrix with fixed distinct $t_j\in(0,1]$. These transforms contract Banach-valued $L^2$, so $\|\Pi_kF\|_{L^2}\le C_5\|F\|_{L^2}$. Put $\rho=1/\sqrt3$ and $F_\rho=\sum_{k=0}^5\rho^{-k}\Pi_kF$, so $F=T_\rho F_\rho$. Jensen's inequality gives $\|T_\rho F_\rho\|_{\mathrm{Banach}}\le T_\rho\|F_\rho\|_{\mathrm{Banach}}$, and scalar Gaussian $L^2$-to-$L^4$ hypercontractivity at this $\rho$ yields

$$
\|F\|_{L^4(\mathrm{Banach})}
\le\|F_\rho\|_{L^2(\mathrm{Banach})}
\le C_5\|F\|_{L^2(\mathrm{Banach})}.
$$

Apply this to the operator norm of $B$ and then apply Paley–Zygmund to $X=\|B\|^2$. It gives $\mathbb P\{X\ge\tfrac12\mathbb EX\}\ge(4C_5^4)^{-1}$, while (9) gives $\mathbb EX\ge cL^{-2}$. This proves (9a), and rules out $\|B\|=o_{\mathbb P}(L^{-1})$ as well as $o_{L^2}(L^{-1})$.

The routine exact-eigenspace estimate for the lift term is

$$
\left\|P_E\frac12\{G,B\}P_E\right\|
=|E|\,\|P_EBP_E\|
\le R\|B\|,
\qquad |E|\le R.
\tag{10}
$$

To use (10) alone to obtain an $o(L^{-1})$ contribution uniformly on a fixed central interval would require $\|B\|=o(L^{-1})$ in the chosen moment norm. Bound (9) prevents that for any exact lift (8) in $L^2(\mathrm{op})$, or in a stronger $L^p$ norm. It does not prevent a separate estimate $\sup_{|E|\le R}\|P_EBP_E\|=o(L^{-1})$, nor cancellation with lower Clifford components. Those would constitute a new central spectral argument, rather than a consequence of an outer factor of $G$ and its bounded central energy.

## Remaining analytic question

The companion [two-path reduction](odd-tree-square-reduction.md) proves $\|V_8^2-W_{16}\|_{L^p(\mathrm{op})}=O_p(L^{-2})$. Thus the tensor isolated here is exactly the remaining leading operator term, rather than one of several unbounded lower components.

The two-path coefficient is compatible with the desired conclusion (1): its normalized trace scale is much smaller than the target operator scale. The calculation therefore does not establish a bad eigenstate or a nonzero limiting correction. It shows precisely why the successful highest-degree central-lift step for the sixth current does not immediately repeat for $V_8^2$.

A proof of (1) can still come from concentration of the centered two-path Gram tensor, a central estimate for an anticommutator factor, or a mechanism outside fixed-degree metric-covariant polynomial lifts. No diagonal estimate for $P_EV_8P_E$ is substituted for the full column norm $\|V_8P_E\|$ here.
