# Hilbert–Schmidt concentration of the Gaussian current frame

Status: the Gaussian derivative frame of the odd current concentrates around its scalar mean in normalized Hilbert–Schmidt norm with a full additional power of $L$. The estimate remains valid when paired with a bounded disorder-dependent spectral filter. It is not operator concentration and does not control a maximum over exact eigenstates. The derivation awaits independent review.

The [entry](../ENTRY.md) was read in full. Use

$$
M=\binom L4,\qquad
V=V_8,\qquad
\mathcal D=\sum_{|I|=4}(\partial_{g_I}V)^2,
\qquad
\|X\|_{2,\tau}^2=\tau(X^\dagger X),
$$

where $\tau$ is the full normalized spin trace. The current $V$ is Hermitian, has Clifford degree eight, and is pure third Gaussian chaos. The Gaussian derivatives in $\mathcal D$ are different from exterior Clifford derivatives.

## Concentration statement

For every fixed finite $p\ge2$,

$$
\boxed{
\bigl\|\mathcal D-3t_LI\bigr\|_{L^p(\|\cdot\|_{2,\tau})}
=O_p(L^{-3}),
\qquad
t_L=\frac{(L)_8(L^2-5L+30)}{9\binom L4^3}.
}
\tag{1}
$$

The exact mean $\mathbb E\mathcal D=3t_LI$ follows from the pure-third-chaos product identity and the [exact covariance](odd-current-trace.md). The [Gaussian frame note](odd-current-lower-chaos-square.md) gives

$$
\Pi_k\mathcal D=(3-k/2)\Pi_k(V^2),\qquad k=0,2,4.
\tag{2}
$$

Here a direct coefficient count proves the stronger Hilbert–Schmidt scale for the two nonconstant chaoses. No operator estimate is inferred from (1).

An immediate consequence, valid without independence, is

$$
\boxed{
\left|\mathbb E\tau\left[B(g)(\mathcal D-3t_LI)\right]\right|
\le C L^{-3}\|B\|_{L^2(\mathrm{op})}.
}
\tag{3}
$$

This is normalized Hilbert–Schmidt Cauchy–Schwarz followed by disorder Cauchy–Schwarz. In particular $B=f(G)$ may be a bounded measurable function of the same realized Hamiltonian. The estimate controls its normalized spectral average, not any individual spectral block.

## Cubic coefficient input

The exact current expansion has the form

$$
V=M^{-3/2}\sum_{\{I,A,B\}}c(I,A,B)g_Ig_Ag_B\,\gamma_{I\triangle A\triangle B},
\qquad |c(I,A,B)|\le C,
\tag{4}
$$

with three distinct quartet supports in each unordered triple. Every nonzero triple has symmetric-difference size eight and a connected intersection graph. These properties follow from the finite Venn classification in [odd-current-trace.md](odd-current-trace.md): the disconnected double-overlap class has coefficient zero. The three surviving classes have a two-edge path, a triple-shared label plus a pair label, or two triple-shared labels.

Each coefficient of a Gaussian derivative of (4) is therefore a degree-two Wick monomial with coefficient bounded by $CM^{-3/2}$. Squaring the derivative and summing its root $I$ leaves only Gaussian chaoses zero, two, and four. The Clifford support of each product is the symmetric difference of its uncontracted quartet supports, because the two root copies cancel.

All coefficients are real in the unphased ordered Majorana-monomial basis. Since $\mathcal D$ is Hermitian and even, its Gaussian-chaos coefficients have only Clifford degrees divisible by four. In particular degrees two, six, and ten vanish after the indicated symmetrization. This adjoint constraint will remove one otherwise leading support configuration.

## Fourth chaos

A fourth-chaos coefficient is a sum over one contracted root quartet $I$, with the two nonzero cubic triples

$$
(I,A,B),\qquad (I,C,D).
\tag{5}
$$

Fix the residual quartet tuple $(A,B,C,D)$, let $U=A\cup B\cup C\cup D$, put $u=|U|$, and let $r=|I\setminus U|$. For fixed residual quartets there are $O(L^r)$ choices of the root with this value of $r$. The root intersects $U$, so $r\le3$.

The two connected triple graphs in (5) form one connected quartet-intersection graph. The union of five connected quartets has at most $4+4\cdot3=16$ labels. If some residual quartets coincide, the upper bound only improves. Hence

$$
u+r\le16,
\qquad u+2r\le19.
\tag{6}
$$

The only case reaching nineteen is $u=13,r=3$. It cancels by Hermiticity. Here is the precise label argument. Since $I$ has only one label $z$ in $U$, connectivity requires $z$ to occur in at least one member of each residual pair $(A,B)$ and $(C,D)$. For the first cubic triple to have output degree eight, $A$ and $B$ must share exactly one additional label $x\ne z$; the same assertion for the second pair gives a shared label $y\ne z$. This follows directly from

$$
|I\triangle A\triangle B|=8:
$$

if $z$ lies in one of $A,B$, their common part has size one; if $z$ lies in both, their common part has size two, one of which is $z$.

If $z$ occurred in three or four residual quartets, or if $x=y$, the residual union would have size at most twelve. Thus $u=13$ forces $z$ to occur in exactly two residual quartets, one from each pair, and forces $x,y,z$ to be distinct. There are no further overlaps. The residual tuple then has exactly three labels of incidence two, so

$$
|A\triangle B\triangle C\triangle D|=16-2\cdot3=10.
$$

This Clifford grade vanishes in the Hermitian real fourth-chaos coefficient. Every surviving residual configuration therefore has

$$
u+2r\le18.
\tag{7}
$$

There are $O(L^u)$ residual tuples of any fixed incidence pattern, and only finitely many such patterns. Their root-summed coefficients have magnitude at most $CL^rM^{-3}$. Gaussian Wick orthogonality, with bounded factorials and the bounded number of assignments to the four slots, gives

$$
\boxed{
\mathbb E\|\Pi_4\mathcal D\|_{2,\tau}^2
\le C L^{18}M^{-6}=O(L^{-6}).
}
\tag{8}
$$

Repeated residual quartets are included: they use fewer physical labels, and their Hermite factorials are bounded by an absolute constant.

## Second chaos

A second-chaos coefficient has two contracted quartets $I,J$ and two residual quartets $A,B$, with nonzero triples

$$
(I,J,A),\qquad (I,J,B).
\tag{9}
$$

The contracted quartets are distinct and are different from each residual quartet. Put $c=|I\cap J|$ and $K=I\cup J$. The degree-eight output condition gives

$$
|A\cap(I\triangle J)|=2-c,
\qquad c\le2,
\tag{10}
$$

and likewise for $B$. If $c=2$, connectivity also forces $A\cap I\cap J\ne\varnothing$ and $B\cap I\cap J\ne\varnothing$. Otherwise the cubic triple would be the canceled disconnected class. Consequently

$$
|A\cap K|,|B\cap K|
\ge
\begin{cases}
2,&c=0,\\
1,&c=1,2.
\end{cases}
\tag{11}
$$

For distinct residual quartets, only $|A\cap B|=0$ or $2$ survive: intersection sizes one and three give the forbidden Clifford grades six and two.

If $A\cap B=\varnothing$, their intersections with $K$ are disjoint. Since $|K|=8-c$, (11) bounds the number of labels of $I\cup J$ outside $A\cup B$ by four, five, and four for $c=0,1,2$, respectively. There are therefore at most $CL^5$ choices of $(I,J)$ once this residual pair is fixed. The residual union has size eight.

If $|A\cap B|=2$, the union of their intersections with $K$ still has size at least two when $c=0$, and at least one when $c=1,2$. There are at most $CL^6$ contracted-pair choices. The residual union has size six.

Each resulting second-chaos coefficient has size at most $CM^{-3}$ times the corresponding contracted-pair count. Thus the two cases give

$$
L^8(L^5M^{-3})^2+L^6(L^6M^{-3})^2
=O(L^{18}M^{-6}).
\tag{12}
$$

The case $A=B$ has scalar Clifford output. It is exactly the radial component from (2) and the scalar regression in the trace note:

$$
\mathsf P_0\Pi_2\mathcal D=6t_L(q-1)I,
\qquad q=M^{-1}\sum_Ig_I^2.
\tag{13}
$$

Its squared norm is $72t_L^2/M=O(L^{-8})$. Gaussian orthogonality and (12) therefore prove

$$
\boxed{
\mathbb E\|\Pi_2\mathcal D\|_{2,\tau}^2=O(L^{-6}).
}
\tag{14}
$$

Equations (8), (14), and the scalar mean prove (1) at $p=2$. Hilbert-space-valued Gaussian hypercontractivity for the polynomial of degree at most four gives every fixed finite $p\ge2$. A selected parity trace changes these bounds by at most a factor of two on squared norms, because the squared difference is an even positive operator.

## Scope

The real-adjoint cancellation of the grade-ten fourth-chaos configuration is essential to the full $L^{-3}$ scale; connectivity alone gives only $L^{-5/2}$. Both would suffice for a gain in bounded normalized spectral averages, but neither supplies a uniform estimate on $P_E\mathcal D P_E$ or on $P_EV^2P_E$. Equation (3) preserves dependence of the spectral filter on the disorder while retaining precisely this averaged scope. No numerical or algebraic diagnostic was rerun for the counting argument.
