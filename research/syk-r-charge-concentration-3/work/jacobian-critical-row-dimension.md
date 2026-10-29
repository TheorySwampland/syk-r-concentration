# The critical odd Jacobian row is necessarily nonzero

Date: 2026-10-28. Status: the symbolic lower bound below is proved for every actual C at the first wall. It rules out a proposed Jacobian-row vanishing criterion and gives no generic RC counterexample.

The [entry](../ENTRY.md) was reread in full. The [actual Jacobian degeneration](direct-principal-jacobian-degeneration.md) fixes the Koszul grading and identifies the row to which this calculation applies. No finite parameter instance or numerical rank is used.

Let $q\ge5$ be odd, $N=3q+3$, $E=\Lambda\mathbb C^N$, and let $C\in E_q$ be arbitrary. Put $J_i=\iota_{e_i^*}C$ and $\mathcal J_C=(J_1,\ldots,J_N)$. The actual Koszul complex has terms

$$
K_i=E(-(q-1)i)\otimes\Lambda^i\mathbb C^N.
$$

In internal degree $2q+1$, its segment at homological degree one is

$$
E_3\otimes\Lambda^2\mathbb C^N
\longrightarrow E_{q+2}\otimes\mathbb C^N
\longrightarrow E_{2q+1}.
\tag{1}
$$

The two maps are the actual correlated Jacobian Koszul maps. For any complex of finite-dimensional vector spaces, the middle homology has dimension at least the dimension of the middle term minus the dimensions of both adjacent terms. Since $N-(2q+1)=q+2$, (1) therefore gives

$$
\boxed{
\dim H_1(\mathcal J_C;E)_{2q+1}
\ge (N-1)\binom N{q+2}-\binom N2\binom N3.
}
\tag{2}
$$

No rank equality or genericity assumption enters this estimate.

## Positivity for the entire first-wall family

For $q\ge5$, one has $N\ge18$ and

$$
5\le q+2\le N/2.
$$

Binomial coefficients increase up to the middle. Thus

$$
\binom N{q+2}\ge\binom N5
=\binom N3\frac{(N-3)(N-4)}{20}.
$$

Using $\binom N2=N(N-1)/2$, the right side of (2) is at least

$$
\frac{(N-1)\binom N3}{20}
\bigl(N^2-17N+12\bigr).
\tag{3}
$$

The last factor is strictly positive throughout the symbolic range:

$$
N^2-17N+12=(N-18)(N+1)+30>0
\qquad(N\ge18).
$$

Consequently

$$
\boxed{H_1(\mathcal J_C;E)_{2q+1}\ne0
\quad\text{for every C and every odd }q\ge5,
\quad N=3q+3.}
\tag{4}
$$

## Scope of the obstruction

The dual critical row in the degeneration note is

$$
H_j(\mathcal J_C;E)_{qj+q+1}.
$$

Its $j=1$ term is exactly (4). Therefore the proposed vanishing of its positive odd part cannot hold uniformly even at the first wall. The nonzero special-fiber classes in (4) need not survive the actual polarized deformation: its differential also contains $C^{[3]},C^{[5]},\ldots,C^{[q]}$ and their higher transfer corrections.

The bound establishes neither a nonzero principal defect nor the survival of a specified exchange eigenspace. Its consequence is that any useful continuation must calculate the actual higher-contraction images or a smaller surviving subquotient, instead of setting this whole odd Koszul row to zero.
