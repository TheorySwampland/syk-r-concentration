# A sixteen-variable auxiliary extension for the nonic window

Date: 2026-10-06. Status: complete analytic assembly with one separately certified small product premise, frozen for fresh whole-proof review. The parent requested the bounded investigation and authorized one 560-dimensional product test. Lacia derived the product-corank reduction, computed that witness, and assembled this proof. `/root/higher_critical_probe/replay` and a separate algebraic checker independently checked the string criterion, product repair, and symmetry scope as contributors. They are not uninvolved reviewers of this complete source. No full auxiliary or physical nonic matrix was constructed.

## Statement and dependency

Import the separately accepted [nonic seed and one-operator foundation](nonic-seed-bridge.md), source SHA-256 `fd207ae3738bd8689e733fb288843db4ec14a0b5f6f3b70066a72fab21a41a81`. It supplies a strong nonic form $D$ on a 25-dimensional space $V$, an actual quadratic $L$ of depth three, and the exact cohomology model for coefficients polynomial in this same $L$.

Import also the [cubic-septic product premise](cubic-septic-product-sixteen.md), source SHA-256 `78779b9a61d4c732d5f9814d0af4f81ab53c552328a6fd7a59412a167bc6bb53`: on a sixteen-dimensional space $X$, the actual product pairing

$$
(\Psi\sigma):\Lambda^3X\longrightarrow\Lambda^{13}X
$$

has maximum rank 558, attained on a nonempty full open of cubic-septic pairs. Its integer coefficient witness has a leading principal 558-minor equal to $52258$ modulo $65521$. The product source, independent replay, and acceptance remain separate from the present assembly.

Under these premises, there are actual forms $\tau\in\Lambda^9X$, $\sigma\in\Lambda^7X$, $\rho\in\Lambda^5X$, and $\Psi\in\Lambda^3X$ such that

$$
\boxed{C=D+\tau+L\sigma+L^2\rho+L^3\Psi}
$$

on dimension 41 satisfies

$$
\boxed{\operatorname{supp}H_C\subseteq[16,25].}
$$

Thus GCW, and hence the accepted RC statement, holds at $(q,N)=(9,41)$ on a nonempty open of the full nonic coefficient space. This conclusion requires fresh acceptance of both the finite product premise and this full assembly. It does not imply dimension 40, strongness of the output, or an all-dimensional theorem.

## Exact model and four maximal maps

The old cohomology has string types

$$
(a,r)=(9,4),(10,4),(10,3),(11,3),(11,2),(12,2),(12,1),(13,1).
$$

Their multiplicities do not enter the injectivity argument. On each shifted $R_r\otimes\Lambda X$, where $R_r=\mathbb C[t]/(t^r)$ and $|t|=2$, the exact differential is left multiplication by

$$
\delta=\tau+t\sigma+t^2\rho+t^3\Psi
$$

up to the common sign $(-1)^a$. Every old degree in a string has parity $a$, so this sign can be removed without changing kernels. All auxiliary products below retain coefficient-on-the-left order.

The excluded low physical degrees are $p\le15$. Their incoming source degrees satisfy $p-9\le6<9$, below every old bottom, so there are no incoming maps in this range. The largest auxiliary offsets $d=p-a$ to be checked are $3,4,5,6$ for lengths $r=1,2,3,4$, respectively. Injectivity there implies it at every smaller nonnegative offset by right-wedging a putative kernel vector with a monomial that remains nonzero on one $t$ component. The final auxiliary degree is at most six, less than sixteen, and different $t$ powers cannot cancel.

The complete maximal maps are

$$
\begin{aligned}
T_1:\Lambda^3X&\longrightarrow\Lambda^{12}X,
&\alpha&\longmapsto\tau\alpha,\\
T_2:\Lambda^4X\oplus t\Lambda^2X
&\longrightarrow\Lambda^{13}X\oplus t\Lambda^{11}X,
&(\alpha,\beta)&\longmapsto(\tau\alpha,\sigma\alpha+\tau\beta),\\
T_3:\Lambda^5X\oplus t\Lambda^3X\oplus t^2X
&\longrightarrow\Lambda^{14}X\oplus t\Lambda^{12}X\oplus t^2\Lambda^{10}X,
&(\alpha,\beta,\gamma)&\longmapsto(\tau\alpha,\sigma\alpha+\tau\beta,\rho\alpha+\sigma\beta+\tau\gamma),\\
T_4:\Lambda^6X\oplus t\Lambda^4X\oplus t^2\Lambda^2X\oplus t^3\mathbb C
&\longrightarrow\Lambda^{15}X\oplus t\Lambda^{13}X\oplus t^2\Lambda^{11}X\oplus t^3\Lambda^9X,\\
T_4(\alpha,\beta,\gamma,\zeta)
&=(\tau\alpha,\sigma\alpha+\tau\beta,\rho\alpha+\sigma\beta+\tau\gamma,\Psi\alpha+\rho\beta+\sigma\gamma+\tau\zeta).
\end{aligned}
$$

Their source and target dimensions are $560\to1820$, $1940\to4928$, $4944\to9948$, and $9949\to16384$. These are dimension counts only. In particular, no matrix of the final size was constructed.

Each injectivity condition defines an open in the same irreducible affine coefficient space

$$
\mathcal P=\Lambda^9X\oplus\Lambda^7X\oplus\Lambda^5X\oplus\Lambda^3X.
$$

It suffices to prove that the four opens are separately nonempty; their finite intersection then gives one simultaneous tuple.

## Accepted coefficient facts

The accepted [generic injection theorem](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/exterior-product-density-rank-stratum-injectivity.md) supplies

$$
\tau:\Lambda^3X\hookrightarrow\Lambda^{12}X,
\qquad
\sigma:\Lambda^4X\hookrightarrow\Lambda^{11}X,
\qquad
\xi:\Lambda^2X\hookrightarrow\Lambda^{13}X
$$

for generic coefficients of degrees $9,7,11$, respectively. Their parameter pairs $(q,p)=(9,3),(7,4),(11,2)$ all satisfy $p<q$ and $16=q+2p+1$.

The accepted cubic theorem at dimension sixteen has closed support $[7,9]$. Consequently a cubic in its good open satisfies

$$
\ker(\Psi:\Lambda^3X\to\Lambda^6X)=\mathbb C\Psi,
\qquad
\ker(\Psi:\Lambda^6X\to\Lambda^9X)=\Psi\Lambda^3X.
$$

It also has

$$
\operatorname{rank}(\Psi:\Lambda^9X\to\Lambda^{12}X)
=\operatorname{rank}(\Psi:\Lambda^4X\to\Lambda^7X)
=\binom{16}{4}-16=1804.
$$

Here duality gives the first equality. Exactness in degree four identifies its kernel with $\Psi X$, and degree-one injection gives that incoming image dimension sixteen. No finite cubic certificate is replayed.

The accepted quintic GCW statement at dimension sixteen has support $[6,10]$, so it supplies

$$
\ker(\rho:\Lambda^5X\to\Lambda^{10}X)=\mathbb C\rho,
\qquad
\rho:\Lambda^2X\hookrightarrow\Lambda^7X,
\qquad
\rho:\Lambda^9X\twoheadrightarrow\Lambda^{14}X.
$$

This quintic case is included in the accepted [coverage record](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/output/RESULTS.md). It also follows directly from the accepted [alphabet and first-gap theorem](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/all-odd-q-lefschetz-depth-and-conditional-first-gap.md): for $q=5$, the inverse-four-form seed at dimension nine and adjacent seed at dimension thirteen already constitute the entire required alphabet, as its Section 6 states, yielding GCW at $3q+1=16$. The last displayed surjection is dual to the degree-two injection.

## Length one and length two

For $T_1$, choose a nine-form $\tau$ with injective degree-three multiplication.

For $T_2$, fix a symplectic quadratic $\omega$ on $X$ and set $\tau=\sigma\omega$. Choose $\sigma$ such that

$$
\sigma:\Lambda^4X\hookrightarrow\Lambda^{11}X,
\qquad
\sigma\omega^2:\Lambda^2X\hookrightarrow\Lambda^{13}X.
$$

The first condition is a nonempty open by generic injection. The second is also nonempty: ordinary symplectic Lefschetz makes $\omega^2:\Lambda^7X\to\Lambda^{11}X$ surjective, and generic eleven-forms have the required degree-two injection. For example, surjectivity follows from the isomorphism $\omega^3:\Lambda^5X\to\Lambda^{11}X$ by factoring off one initial power of $\omega$. These two opens in the seven-form space intersect.

Then $T_2=0$ gives $\sigma(\alpha+\omega\beta)=0$, so $\alpha=-\omega\beta$. Its first row becomes $-\sigma\omega^2\beta=0$, forcing $\beta=0$ and $\alpha=0$. This special relation between $\tau$ and $\sigma$ is only a witness for nonemptiness of the length-two open.

## Length three and a linear product repair

There is a nonempty open of actual quintic-nine-form pairs $(\rho,\tau)$ for which

$$
P=\rho\tau:X\xrightarrow{\sim}\Lambda^{15}X.
$$

To prove nonemptiness, first take a good quintic $\rho$ with the displayed surjection $\rho:\Lambda^9X\to\Lambda^{14}X$. Choose a symplectic quadratic $\omega$ and lift $\omega^7$ through that map, so $\rho\tau=\omega^7$. Ordinary Lefschetz makes $\omega^7:X\to\Lambda^{15}X$ an isomorphism. Nonvanishing of this product determinant is therefore a nonempty open in the full pair space.

Intersect it with the independent nonempty opens where $\rho$ satisfies quintic GCW at sixteen and $\tau:\Lambda^3X\to\Lambda^{12}X$ is injective. This gives one pair satisfying all three requirements. The initially chosen lift need not already be in the latter open.

Set $\sigma=0$. If $T_3(\alpha,\beta,\gamma)=0$, its last row is $\rho\alpha+\tau\gamma=0$. Multiplying on the left by $\rho$ gives $P\gamma=0$, because $\rho^2=0$. Thus $\gamma=0$, and quintic exactness gives $\alpha=c\rho$. The first row becomes $c\tau\rho=-cP=0$, so $c=0$. The middle row then gives $\tau\beta=0$, hence $\beta=0$. This proves the length-three open is nonempty.

## A support bound for the product premise

Let $T=\Psi\sigma$ be a product whose degree-three map has corank two. Then

$$
T:\Lambda^2X\longrightarrow\Lambda^{12}X
$$

is injective. Indeed, suppose $0\ne b\in\Lambda^2X$ were killed. Choose a Darboux basis in which $b=x_0x_1+b'$ with $b'\in\Lambda^2W$ and $\dim W=14$. Restricting $x\mapsto bx$ to $W$ and projecting to $x_0x_1W$ proves

$$
\dim(bX)\ge14.
$$

Every member of $bX$ would lie in the cubic kernel of $T$, contradicting its dimension two. This elementary bound concerns a fixed actual bivector, with no decomposability assumption.

## Length four and the genuine nine-form repair

Intersect the nonempty maximum-product-rank open with the independent cubic-GCW and septic degree-four injection opens in the full pair space. Choose a pair $(\Psi,\sigma)$ in this intersection. Its product kernel has the form

$$
\ker(T:\Lambda^3X\to\Lambda^{13}X)=\langle\Psi,a\rangle
$$

for some $a\notin\mathbb C\Psi$. Cubic exactness in degree three implies

$$
A=\Psi a\ne0\quad\text{in }\Lambda^6X.
$$

Choose $\tau\in\Lambda^9X$ satisfying both

$$
\Psi\tau\notin T\Lambda^2X,
\qquad
\tau A\ne0.
$$

These are separate nonempty opens in the same nine-form space. For the first, the linear map $\tau\mapsto\Psi\tau$ has image dimension 1804, while $T\Lambda^2X$ has dimension $\binom{16}{2}=120$ by the support lemma; the latter is contained in the former since $T b=\Psi(\sigma b)$. Its inverse image is therefore a proper linear subspace. For the second, wedge multiplication by a nonzero six-vector cannot annihilate every nine-vector in dimension sixteen: extend any nonzero six-coordinate coefficient by a disjoint nine-element support. Thus its nonvanishing locus is nonempty. The two opens intersect.

Set $\rho=0$. Suppose $T_4(\alpha,\beta,\gamma,\zeta)=0$. Its last row reads

$$
\Psi\alpha+\sigma\gamma+\tau\zeta=0.
$$

Multiplication on the left by $\Psi$ gives

$$
T\gamma+(\Psi\tau)\zeta=0.
$$

The first choice of $\tau$ forces $\zeta=0$. The support lemma then gives $\gamma=0$. The original last row reduces to $\Psi\alpha=0$, so cubic exactness in degree six gives $\alpha=\Psi b$ for some $b\in\Lambda^3X$.

The third row is now $\sigma\beta=0$, and septic degree-four injection gives $\beta=0$. The second row is $\sigma\Psi b=-T b=0$, so $b=u\Psi+va$. Hence $\alpha=vA$. Finally, the first row is $v\tau A=0$, and the second choice of $\tau$ gives $v=0$. All four inputs vanish, proving injectivity.

The initial product pairing is necessarily singular. The proof uses its exact two-dimensional kernel and the actual nine-form row to remove the surviving six-form direction; it does not demand an impossible invertible cubic product map.

## Simultaneous tuple and physical conclusion

All four maximal-map injectivity opens are nonempty in $\mathcal P$, so they intersect. The different special choices used for separate witnesses are not imposed simultaneously. Every string differential is then injective in physical degrees $p\le15$, including all lower offsets. Since no incoming maps occur there, the exact one-operator model gives $H_C^p=0$ in that range.

Perfect exterior duality for the actual nonic differential on dimension 41 gives $H_C^p=0$ for $p\ge26$. The remaining support is contained in $[16,25]$, exactly $|2p-41|\le9$. These finitely many vanishings are open in the full coefficient space; the constructed family therefore supplies a nonempty full generic open. The accepted GCW-to-RC implication yields the stated fixed-parameter RC conclusion after the independent checks pass.

## Symmetry scope

There is no omitted parity obstruction from the equivalent six-variable symplectic slice. Let $W$ have dimension six and symplectic quadratic $\omega$. The primitive $\mathrm{Sp}(W)$ summands of $\Lambda W$ have degrees $j=0,1,2,3$ and quadratic strings of lengths $4-j$. The restricted actual form

$$
C'=\tau+\omega\sigma+\omega^2\rho+\omega^3\Psi
$$

on $W\oplus X$ acts by precisely the four maximal maps above on their multiplicity spaces at the core degree-six map to degree fifteen. The latter target is dual to degree seven, rather than to degree six. Thus the multiplicity maps are rectangular, with the dimensions already listed. The alternating or symmetric invariant pairing on the primitive representation does not impose an even-rank condition on a nonexistent self-paired square multiplicity block. This symmetry check alone would not establish injectivity; the actual coefficient constructions above do.

The 560-dimensional product certificate is the only new finite rank premise. Its generator, JSON, and fresh independent replay are bound in the separate product source. No claimed full physical rank follows merely from a deficient modular computation: the certified nonzero minor proves the exact product rank, and the remaining conclusion is the analytic assembly above.
