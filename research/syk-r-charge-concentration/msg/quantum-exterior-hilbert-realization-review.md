# Independent review of the exterior quotient realization

Date: 2026-10-06. Reviewer: Lacia, independent mathematical audit lane `quantum_hilbert_audit`.

## Verdict

**PASS.** The complete source proves that, for every odd $q\ge3$ and every even $N\ge q$, the formal RC principal-quotient Hilbert function is the Hilbert function of an ordinary homogeneous exterior monomial quotient. The quantum algebra convention, centered-string decomposition, right-ideal orientation, quotient identity, initial-support transfer, and exact count of new degree-$(q+1)$ generators are correct.

The source correctly restricts the resulting obstruction-method limitation to conditions necessary for **all** homogeneous exterior quotients. It does not rule out restrictions specific to ordinary principal ideals, even when such restrictions can be expressed using Hilbert coefficients alone. It produces no ordinary principal-form witness, no new generic RC dimension, and no counterexample.

## Source binding

The reviewed source is [quantum-exterior-hilbert-realization.md](quantum-exterior-hilbert-realization.md), read in full with SHA-256

```text
84b10d789612a4265095d65a16dd10f242747dcad5240991bbcec9463e59a477
```

This review binds that complete version, including its statement, provenance, elementary proof, scope qualification, and final principal-lifting discussion. The source and the imported input were not edited.

The exact conjecture and even-to-all-dimensional implication were checked against the complete [fixed baseline](../input/conjectures.baseline.tex). The complete [archived root-of-unity comparison](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/root-unity-q-complex-primary.md) and its [ordinary-exterior obstruction companion](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/root-unity-ordinary-exterior-obstructions.md) were read during the independent audit. The [abstract self-dual realization](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/all-q-abstract-self-dual-rank-realization-oct4.md), especially its final scalar-identity qualification, was used to assess the precise added content.

The proof audit uses direct algebra, with no numerical rank calculation or sampling. The tensor decomposition is verified below without treating a literature theorem as an unexamined hypothesis. A separately delegated full-source check at the same hash independently confirmed the initial-support transfer, generator count, and principal-specific scope limitation.

## Quantum model

The squarefree multiplication law is associative. For pairwise disjoint supports, both bracketings have exponent

$$
\operatorname{inv}(S,T)+\operatorname{inv}(S,U)+\operatorname{inv}(T,U).
$$

If any supports overlap, both bracketings vanish. Reordering proves that the displayed relations span by ordered squarefree words, while this explicit associative model proves their linear independence. Thus the asserted PBW basis and binomial graded dimensions are valid.

Left multiplication by $x_i$ contributes one factor of $\omega$ for each old index smaller than $i$. It is therefore exactly the archived insertion operator, with no sign or inverse-parameter discrepancy. The permutation inversion sum gives $z^r=[r]_\omega!\sum_{|S|=r}x_S$. Exact order $2q$ implies $[q]_\omega!\ne0$ and $[2q]_\omega=0$, establishing $c=z^q\ne0$ and $c^2=0$.

For $Q=L_c$, its image is $cA_\omega$, a right ideal. The source correctly uses $A_\omega/cA_\omega$ only as a graded right module or vector-space quotient. It does not assume that $c$ is central, normal, or that this right ideal is two-sided.

## String calculation

The source appends the largest variable. If an old normalized string has $v_k$ in degree $s+k$, put

$$
a_k=v_k,\qquad b_k=\omega^s v_kx_{N+1}.
$$

Since $x_{N+1}v_k=\omega^{s+k}v_kx_{N+1}$, this gives exactly

$$
Da_k=a_{k+1}+\omega^k b_k,\qquad Db_k=b_{k+1}.
$$

The two sectors have the stated degrees $s+k$ and $s+k+1$. More generally, for the relevant indices,

$$
D^r a_k=a_{k+r}+\omega^k[r]_\omega b_{k+r-1}.
$$

For $j<\ell=2q$, the $a_0$ chain has length $j+1$, since $D^ja_0=[j]_\omega b_{j-1}\ne0$. For $j\ge2$, the proposed second generator

$$
w=a_1-\omega[j-1]_\omega b_0
$$

satisfies

$$
D^rw=a_{r+1}-\omega^{r+1}[j-1-r]_\omega b_r
\qquad(0\le r\le j-1).
$$

Hence $D^{j-1}w=0$ and $D^{j-2}w=a_{j-1}-\omega^{j-1}b_{j-2}\ne0$. In the overlap of degree $s+k$, for $1\le k\le j-1$, the two vectors have coordinates

$$
D^ka_0=a_k+[k]_\omega b_{k-1},\qquad
D^{k-1}w=a_k-\omega^k[j-k]_\omega b_{k-1}.
$$

Their determinant is

$$
-\omega^k[j-k]_\omega-[k]_\omega=-[j]_\omega\ne0.
$$

This verifies the claimed direct sum, all degrees, and both endpoint lengths. At $j=1$ the second string is absent.

At $j=\ell$, $a_0$ and $b_0$ each generate a length-$\ell$ string. The $a_0$ chain retains a nonzero $a_k$ coordinate throughout its range, so it is independent of the $b_0$ chain. Their dimensions exhaust the tensor product. In particular, projective strings cannot produce later nonprojective strings.

Both nonprojective summands increase their center by $1/2$. Starting from $J_1[0]$, their center after $N$ variables is therefore $N/2$. On a length-$j$ string, the kernel and image of $D^q$ leave exactly the positions

$$
\max(0,j-q)\le k\le\min(j-1,q-1).
$$

They are centered at $(j-1)/2$ and have endpoint separation at most $q-1$. Length-$2q$ strings contribute no cohomology. The asserted support bound follows.

For even $N$, the integer interval from $N/2-(q-1)/2$ to $N/2+(q-1)/2$ contains exactly $q$ consecutive degrees, hence exactly one degree per residue. Because $N\ge q+1$, all these degrees lie in the grading range. Each is the unique nearest-to-middle degree of its residue. Euler–Poincare and the baseline index sign therefore give exactly $P^{\mathrm{RC}}_{N,q}$.

## Hilbert transfer

Writing $r_p=\operatorname{rank}Q_p$ and $b_p=\binom Np$, the quotient and cohomology dimensions are

$$
a_p=b_p-r_{p-q},\qquad h_p=b_p-r_{p-q}-r_p.
$$

Eliminating the rank series gives the displayed principal-quotient identity. This is valid for the quantum right ideal independently of any ordinary exterior realization.

For the initial-support step, ordinary degreelex order on squarefree exponent vectors is compatible with adjoining the same index when it is absent from both supports. If $x_S$ leads $f$ and $j\notin S$, its term survives in $fx_j$ with nonzero coefficient. Each lower term either vanishes or remains lower. Distinct surviving supports cannot collide after adjoining the same index. Thus the leading support is $S\cup\{j\}$, and the leading-support family is upward closed.

The source takes leading monomials of **all** elements in each homogeneous component of the right ideal. Degreewise echelon reduction therefore equates their number with that component's dimension. This is essential: taking only the leading monomial of $c$ would not preserve the Hilbert function.

The resulting support span in the ordinary exterior algebra is a homogeneous monomial ideal and has the same component dimensions. This establishes the claimed Hilbert function with no unproved degeneration or lifting assumption.

## Generator count

The ideal vanishes below degree $q$ and has dimension one in degree $q$. If $N\ge q+3$, then

$$
1<\frac{N-q+1}{2},
$$

so degree one is strictly below the comparison cohomology window. There is no incoming differential, and $Q_1$ is injective. Consequently the degree-$(q+1)$ ideal component has dimension $N$.

The sole degree-$q$ monomial has exactly $N-q$ immediate squarefree multiples. The other $q$ monomials in degree $q+1$ cannot have an ideal divisor of lower degree, so they are precisely $q$ new minimal generators. This uses only the Hilbert function and holds for every monomial realization of it.

At $N=q+1$, the separate principal-monomial claim also holds: the only nonzero ideal components have dimensions one in degrees $q$ and $q+1$, which is the ideal generated by any squarefree degree-$q$ monomial in $q+1$ variables.

## Scope

The theorem excludes a contradiction obtained solely from necessary conditions for unrestricted homogeneous exterior-quotient Hilbert functions. Ordinary Kruskal–Katona or unrestricted Hilbert-function cone inequalities fall within this scope. Principal-specific restrictions on possible initial ideals, Betti tables, lifting, or multiplication do not. A principal-specific condition remains outside the theorem even if its final formulation involves only Hilbert coefficients.

The result improves on the scalar cokernel statement of the archived abstract realization by exhibiting an actual ordinary exterior quotient with that series. It does **not** assert a simultaneous realization of all structures considered in that earlier theorem. In particular, this proof supplies none of the following:

* An ordinary exterior self-dual square-zero differential whose image is the constructed monomial ideal.
* A compatible boundary–cycle ideal pair, an annihilator identity, or a square-zero condition on the monomial ideal itself.
* A perfect cohomological pairing induced from ordinary exterior multiplication.
* An ordinary principal lift of the constructed ideal, or of another ideal with the same Hilbert function.

Combining ideal structure with any of those extra compatibility requirements therefore remains a possible source of an obstruction. The new quotient realization and the previous abstract self-dual realization must not be described as a simultaneous realization on one ordinary exterior complex.

Finally, the source's claim that principal lifts in every even dimension would suffice for the full RC target is justified by the baseline's all-dimensional equivalence. A lift gives an ordinary even-dimensional RC witness; upper semicontinuity makes the required concentration generic. For an odd $N>q$, an even-dimensional witness in $N-1$ variables can be extended by one spectator generator, giving the baseline's closed-window condition in dimension $N$. The case $N=q$ is immediate. This implication does not fix odd-dimensional endpoint multiplicities and does not claim that the quantum comparison's zero endpoints lift.

The reviewed source is accepted as a proof of the stated unrestricted exterior-quotient realization and its carefully limited methodological consequence. Full RC remains unresolved by this construction.
