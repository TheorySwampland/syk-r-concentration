# Exterior quotient realization of the formal RC Hilbert function

Date: 2026-10-06. Status: complete direct proof, submitted for independent review. This proves a limitation of Hilbert-function constraints for arbitrary exterior quotients. It neither produces an ordinary principal-form witness nor establishes new concentration coverage.

## Statement

Fix an odd integer $q\ge3$ and an even integer $N\ge q$. Let $P^{\mathrm{RC}}_{N,q}(t)$ be the cohomology polynomial prescribed by the fixed RC conjecture: its coefficient in the unique nearest-to-middle degree of each residue is the absolute Euler index, and all other coefficients vanish. Define the formal principal-quotient polynomial by

$$
A^{\mathrm{RC}}_{N,q}(t)
=\frac{(1+t)^N+t^qP^{\mathrm{RC}}_{N,q}(t)}{1+t^q}.
$$

**Theorem.** There is a homogeneous squarefree monomial ideal $J\subset E_N=\Lambda\mathbb C^N$ such that

$$
\operatorname{Hilb}(E_N/J,t)=A^{\mathrm{RC}}_{N,q}(t).
$$

In particular, the displayed quotient is a polynomial with nonnegative integer coefficients, and it satisfies every necessary Hilbert-function restriction valid for all homogeneous quotients of $E_N$, including the full exterior Kruskal–Katona restrictions. This statement holds uniformly in $q,N$; no asymptotic or finite sample qualification is involved.

For $N\ge q+3$, every monomial ideal with this Hilbert function has one minimal generator in degree $q$ and exactly $q$ additional minimal generators in degree $q+1$. Thus the monomial realization itself is necessarily nonprincipal.

The limitation is precise. Restrictions specific to principal ideals, their possible initial ideals, graded Betti tables, or exterior multiplication can still exclude a proposed profile. Even such a principal-specific restriction might ultimately be written using Hilbert coefficients alone. The theorem only rules out a contradiction from restrictions necessary for **all** homogeneous exterior quotients.

## Provenance

The imported [root-of-unity comparison](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/root-unity-q-complex-primary.md) already constructs a degree-$q$ square-zero comparison differential with the required central support. Its source is the tensor fusion rule in Cibils–Solotar–Wisbauer, [Theorem 5.2](https://www.math.uni-duesseldorf.de/~wisbauer/fulltext.pdf), with primitive root of order $2q$; this theorem and its conventions were checked again in the primary paper. The comparison differential and its obstruction to ordinary exterior realization are not new results here.

The added step is to recognize that comparison differential as multiplication in a quantum exterior algebra, then transfer the Hilbert function of its principal right ideal to an ordinary exterior monomial ideal. The proof below includes the elementary tensor calculation, so the claimed support does not rely on an unexplained appeal to a fusion analogy.

## Quantum exterior algebra

Choose a primitive $2q$-th root $\omega\in\mathbb C$, and let $A_\omega$ be the graded algebra on $x_1,\ldots,x_N$ with relations

$$
x_i^2=0,\qquad x_ix_j=\omega x_jx_i\quad(i>j).
$$

Its ordered squarefree monomials $x_S=x_{i_1}\cdots x_{i_s}$, with $i_1<\cdots<i_s$, form a basis. One can verify this without a basis theorem: define the product of disjoint-support basis vectors by

$$
x_Sx_T=\omega^{\operatorname{inv}(S,T)}x_{S\cup T},\qquad
\operatorname{inv}(S,T)=\#\{(s,t)\in S\times T:s>t\},
$$

and define it to be zero for overlapping supports. The additivity of the inversion count proves associativity, and this multiplication has exactly the displayed relations. In particular $\dim(A_\omega)^p=\binom Np$.

Set $z=x_1+\cdots+x_N$, let $D=L_z$ be left multiplication, and put $c=z^q$, $Q=D^q=L_c$. The coefficient of each ordered $r$-set in $z^r$ is

$$
[r]_\omega!=\prod_{j=1}^r[j]_\omega,
\qquad [j]_\omega=1+\omega+\cdots+\omega^{j-1}.
$$

This follows by summing inversion weights over the permutations of that set. Repeated indices contribute zero. Therefore $z^{2q}=0$, since $[2q]_\omega=0$, while $c\ne0$ because $N\ge q$ and $[q]_\omega!\ne0$. Hence $Q^2=0$ and $Q$ has degree $q$.

On the subset basis, $D$ is the comparison operator

$$
Dx_S=\sum_{i\notin S}\omega^{\#\{j\in S:j<i\}}x_{S\cup\{i\}}.
$$

The image $cA_\omega$ is a homogeneous **right** ideal. No centrality of $c$ is assumed, and $A_\omega/cA_\omega$ is used as a graded right module, not as a quotient algebra.

## Elementary centered-string calculation

Write $\ell=2q$. A string $J_j[s]$ has basis $v_0,\ldots,v_{j-1}$ in degrees $s,\ldots,s+j-1$ and differential $v_k\mapsto v_{k+1}$, with the last image zero. Since $D^\ell=0$, its graded Jordan decomposition has such strings with $1\le j\le\ell$.

Adding the last variable to the quantum exterior algebra tensors the old graded space with a two-dimensional space. On an old string, after rescaling the basis in the new-variable sector by the nonzero scalar $\omega^s$, the new differential has bases $a_k,b_k$ and formulas

$$
Da_k=a_{k+1}+\omega^k b_k,\qquad Db_k=b_{k+1},
$$

where $a_k$ has degree $s+k$, $b_k$ has degree $s+k+1$, and symbols outside $0\le k<j$ are zero.

For $j<\ell$, the vector $a_0$ generates a string of length $j+1$, because

$$
D^r a_0=a_r+[r]_\omega b_{r-1},\qquad
D^j a_0=[j]_\omega b_{j-1}\ne0.
$$

If $j\ge2$, the vector

$$
w=a_1-\omega[j-1]_\omega b_0
$$

generates a string of length $j-1$: $D^{j-1}w=0$, while $D^{j-2}w=a_{j-1}-\omega^{j-1}b_{j-2}\ne0$. In each overlapping degree the two string vectors have coefficient determinant $-[j]_\omega\ne0$. They thus give a direct sum, with the absent length-zero string understood when $j=1$:

$$
J_j[s]\otimes J_2[0]\cong J_{j+1}[s]\oplus J_{j-1}[s+1]
\qquad(j<\ell).
$$

For $j=\ell$, $[j]_\omega=0$, so $a_0$ generates a length-$\ell$ string, and $b_0$ generates a second length-$\ell$ string starting one degree later. The first has a nonzero $a_k$ coordinate in every degree in its range, whereas the second only has $b_k$ coordinates, so they are independent. Thus

$$
J_\ell[s]\otimes J_2[0]\cong J_\ell[s]\oplus J_\ell[s+1].
$$

Starting with $J_1[0]$ at $N=0$, induction shows that every string of length $j<\ell$ is centered at $N/2$, namely

$$
s=\frac{N-j+1}{2}.
$$

The length-$\ell$ strings contribute no $Q=D^q$ cohomology. On a shorter string, its $Q$-cohomology is represented by the positions

$$
\max(0,j-q)\le k\le\min(j-1,q-1).
$$

These positions are centered at $(j-1)/2$ and have width at most $q-1$. Consequently

$$
H^p(A_\omega,Q)=0
\quad\text{whenever}\quad
\left|p-\frac N2\right|>\frac{q-1}{2}.
$$

For even $N$ and odd $q$, this contains exactly one degree from every residue modulo $q$. The residue complex has dimensions $\binom Np$, so Euler–Poincare and the fixed exact index sign give

$$
\operatorname{Hilb}(H(A_\omega,Q),t)=P^{\mathrm{RC}}_{N,q}(t).
$$

This conclusion is only a comparison differential until the next Hilbert-function transfer; it does not identify $Q$ with ordinary exterior multiplication.

## Exact quotient identity

Let $R(t)=\sum_p\operatorname{rank}(Q:(A_\omega)^p\to(A_\omega)^{p+q})t^p$ and $B(t)=(1+t)^N$. Rank-nullity gives

$$
\operatorname{Hilb}(A_\omega/cA_\omega,t)=B(t)-t^qR(t),
\qquad
P^{\mathrm{RC}}_{N,q}(t)=B(t)-(1+t^q)R(t).
$$

Eliminating $R$ yields

$$
\operatorname{Hilb}(A_\omega/cA_\omega,t)=A^{\mathrm{RC}}_{N,q}(t).
$$

This calculation uses the actual principal right ideal in the quantum algebra, not a hypothetical ordinary principal ideal.

## Transfer to an ordinary exterior quotient

Fix a degree-lexicographic order on the squarefree support monomials. Let $\mathcal M_p$ consist of the leading monomials of all nonzero elements of $(cA_\omega)^p$. Row reduction in the finite-dimensional degree-$p$ space gives

$$
|\mathcal M_p|=\dim(cA_\omega)^p.
$$

If $x_S\in\mathcal M_p$ and $j\notin S$, choose a homogeneous element $f$ of the right ideal with leading monomial $x_S$. The leading term of $fx_j$ is a nonzero scalar multiple of $x_{S\cup\{j\}}$. Indeed terms containing $j$ vanish, and on the remaining terms adding the same disjoint index preserves the lexicographic comparison. Hence $\mathcal M=\bigcup_p\mathcal M_p$ is closed under adjoining new indices.

In the ordinary exterior algebra $E_N$, let $J$ be the span of the basis monomials $e_S$ whose support lies in $\mathcal M$. The upward-closure property makes $J$ a homogeneous monomial ideal. Degree by degree it has the same dimension as $cA_\omega$. Therefore

$$
\operatorname{Hilb}(E_N/J,t)
=\operatorname{Hilb}(A_\omega/cA_\omega,t)
=A^{\mathrm{RC}}_{N,q}(t),
$$

proving the theorem. This is a transfer of monomial supports and Hilbert functions; no deformation of ordinary principal multiplication has been constructed.

## Exact loss of principality

The right ideal $cA_\omega$ has no component below degree $q$, and its degree-$q$ component is one-dimensional. Thus $J$ has exactly one degree-$q$ monomial generator.

If $N\ge q+3$, degree one lies strictly below the comparison homology window. There is no incoming differential in that degree, so $Q:(A_\omega)^1\to(A_\omega)^{q+1}$ is injective and $\dim J_{q+1}=N$. The one degree-$q$ monomial has exactly $N-q$ distinct degree-$(q+1)$ multiples. The remaining

$$
N-(N-q)=q
$$

monomials of $J_{q+1}$ must be new minimal generators. This argument applies to every monomial ideal having the same Hilbert function.

The first possible even dimension $N=q+1$ is outside this assertion; a principal monomial realization is possible there. No odd-$N$ endpoint claim is included: the quantum comparison has zero tied endpoints, while ordinary principal multiplication can force positive endpoint multiplicity by skew parity.

## Remaining theorem

To turn this construction into an RC proof, one would need an ordinary principal-lifting statement: for every even $N$ and odd $q$, some monomial realization of this Hilbert function must lie in the initial-ideal locus of an ordinary principal ideal $(C)\subset E_N$. It would suffice, more strongly, to prove that the specific $J$ produced above has such a lift.

Hilbert-function compatibility does not establish that lifting statement. The construction separates the unrestricted quotient problem, which is solved here for the formal profile, from the unresolved principal exterior multiplication problem. It gives no new generic RC dimension and no counterexample to the fixed conjecture.
