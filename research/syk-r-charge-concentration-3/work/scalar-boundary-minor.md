# Boundary cofactor and elementary Schur elimination

Date: 2026-10-28. Status: the operator identities, elimination formula and obstruction below are proved by the displayed arguments. The actual scalar $\gamma_n$ remains unresolved.

Put $d=n+1$ and

$$
T=T_n\big|_{\Lambda_d},\qquad
T_n=\sum_{r=0}^{n}c_r M_{e_r[2X]}D_r,
\qquad c_r=\binom{2n}{r}^{-1},\qquad D_r=h_r^\perp.
$$

The pinned stable accretivity theorem makes $T$ invertible. Its real determinant is positive: its real eigenvalues are positive, and its nonreal eigenvalues occur in conjugate pairs. The target remains

$$
\gamma_n=(T^{-1}e_d)[1].
$$

The [previous scalar note](stable-scalar.md) identifies this with the inverse matrix coefficient from $e_d$ to $e_1^d$ in the elementary-product basis. The present note retains all terms of $T$, removes an entire block by a finite Schur calculation, and identifies a first exact positive cancellation in the boundary cofactor. No finite-instance probe is used.

## Exact elimination of the block without an elementary degree-one factor

Decompose

$$
\Lambda_d=U\oplus W,
\qquad
U=\operatorname{span}\{e_\lambda:\lambda\vdash d,\ m_1(\lambda)=0\},
\qquad W=e_1\Lambda_{d-1}.
\tag{1}
$$

This is the elementary-coordinate decomposition; it is not the positive-Fock orthogonal decomposition. Write

$$
T=\begin{pmatrix}I+N&B\\ C&D\end{pmatrix}
\tag{2}
$$

relative to (1).

**Proposition.** The matrix $N$ strictly increases elementary factor count, and

$$
N^{\lfloor d/2\rfloor}=0,
\qquad
\det(I+N)=1,
\qquad
(I+N)e_d=e_d.
\tag{3}
$$

Indeed,

$$
D_r e_\lambda=[z^r]\prod_i(e_{\lambda_i}+z e_{\lambda_i-1}),
\qquad
e_r[2X]=\sum_{j=0}^r e_j e_{r-j}.
\tag{4}
$$

For a source in $U$, every original factor has index at least two. If selecting an index-two factor introduces $e_1$, the resulting term cannot contribute back to $U$. In every surviving $U$-term, all original factors persist with index at least two. For $r>0$, the multiplier in (4) supplies at least one additional positive-index elementary factor. Thus factor count strictly increases. Its maximum in $U$ is $\lfloor d/2\rfloor$, proving nilpotence. Finally,

$$
Te_d=e_d+2c_1 e_1e_{d-1},
$$

so projection to $U$ fixes $e_d$.

Consequently the inverse in (3) is the exact finite polynomial

$$
(I+N)^{-1}=\sum_{j=0}^{\lfloor d/2\rfloor-1}(-N)^j.
\tag{5}
$$

Define the actual Schur complement

$$
A=D-C(I+N)^{-1}B:W\longrightarrow W.
\tag{6}
$$

It is invertible, and $\det A=\det T>0$. Solving $T(u+w)=e_d$ gives

$$
Aw=-Ce_d=-\frac1n e_1e_{d-1}.
$$

Every element of $U$ evaluates to zero on one variable. Therefore

$$
\boxed{
\gamma_n=-\frac1n\left(A^{-1}(e_1e_{d-1})\right)[1].
}
\tag{7}
$$

After the vector-space identification $W=e_1\Lambda_{d-1}$, put

$$
\widehat A=e_1^{-1}A e_1:\Lambda_{d-1}\longrightarrow\Lambda_{d-1}.
$$

Then the full-term degree reduction is

$$
\boxed{
\gamma_n=-\frac1n(\widehat A^{-1}e_{d-1})[1].
}
\tag{8}
$$

This reduces the matrix size from $\operatorname{part}(d)$ to $\operatorname{part}(d-1)$. It does not identify $\widehat A$ with a lower-degree copy of $T_n$.

## First reduced column has competing signs

The first column of $\widehat A$ can be computed with all terms retained. For $n\ge4$,

$$
\boxed{
\begin{aligned}
\widehat A e_n={}&(1+2c_1)e_n
+(2c_1+c_2-4c_1c_2)e_1e_{n-1}\\
&-(4c_1c_2+4c_2^2)e_2e_{n-2}
-2c_2^2e_1^2e_{n-2}.
\end{aligned}
}
\tag{9}
$$

To derive it, formula (4) gives

$$
T(e_1e_n)
=(1+2c_1)e_1e_n
+(2c_1+c_2)e_1^2e_{n-1}
+2c_2e_2e_{n-1}.
$$

Here $e_2e_{n-1}\in U$, and $(I+N)e_2e_{n-1}=e_2e_{n-1}$. Its $W$-projection is

$$
C(e_2e_{n-1})
=2c_1e_1^2e_{n-1}
+(2c_1+2c_2)e_1e_2e_{n-2}
+c_2e_1^3e_{n-2}.
$$

Subtracting $2c_2C(e_2e_{n-1})$ and dividing by $e_1$ proves (9). The positive off-diagonal coefficient satisfies

$$
2c_1+c_2-4c_1c_2
=\frac{2(n^2-1)}{n^2(2n-1)}>0,
\tag{10}
$$

while both displayed negative coefficients are nonzero. Thus direct iteration of (8) as a family of positive elementary matrices is unavailable. Nor does the original accretivity automatically pass to (6), since decomposition (1) is not orthogonal for that inner product.

## No simultaneous ordering makes the elementary matrix totally nonnegative

Consider the three partitions

$$
\lambda=(n,1),\qquad
\mu=(n-1,2),\qquad
\nu=(n-1,1,1),\qquad n\ge4.
$$

With rows as outputs and columns as inputs, their principal submatrix is

$$
\boxed{
\begin{pmatrix}
a&0&0\\
u&1&b\\
v&w&c
\end{pmatrix},
\quad
\begin{aligned}
a&=1+2c_1,&u&=2c_2,&v&=2c_1+c_2,\\
w&=2c_1,&c&=1+4c_1+c_2,
&b&=2c_2+2c_3\mathbf1_{n=4}.
\end{aligned}
}
\tag{11}
$$

All entries follow directly from (4). The single indicator occurs because the $r=3$ contribution from $e_3e_1^2$ to $e_3e_2$ has the same elementary target when $n=4$; no instance matrix is assembled.

Every simultaneous ordering of these three rows and columns has a negative two-by-two minor. Reversal preserves two-by-two minor signs, so there are three cases.

* In order $\lambda,\mu,\nu$, the minor with rows $\mu,\nu$ and columns $\lambda,\mu$ is

    $$
    uw-v=-\frac{2(n^2-1)}{n^2(2n-1)}<0.
    $$

* In order $\lambda,\nu,\mu$, the minor with rows $\nu,\mu$ and columns $\lambda,\nu$ is $vb-uc$. Since $b\le2c_2+2c_3$ and $c_3/c_2=3/(2n-2)$,

    $$
    vb-uc
    \le2c_2\left[-\left(1+\frac1n\right)
    +\frac{3}{(n-1)(2n-1)}\right]<0.
    $$

* In order $\mu,\lambda,\nu$, the minor with rows $\mu,\lambda$ and columns $\lambda,\nu$ is $-ab<0$.

Hence, for every $n\ge4$, no simultaneous permutation of the full elementary row and column basis makes the matrix totally nonnegative. Positive diagonal row or column rescaling cannot change this conclusion, since it preserves minor signs.

The same three vertices also exclude every real diagonal sign conjugation to a matrix with nonpositive off-diagonal entries. Their underlying positive-entry graph contains a triangle: $u,v,w>0$. Making all three corresponding edges negative would require three pairwise opposite vertex signs, which is impossible. This strengthens the failure of the particular factor-count sign conjugation recorded previously.

These statements concern the indicated class of elementary-basis transformations. They do not exclude a different basis, different row and column bases, or positivity of the single boundary cofactor.

## Exact cofactor path expansion

Let $\mathcal P_d$ be the partitions of $d$, and write $t_{\eta\xi}=[e_\eta]Te_\xi$. Put $a_0=(d)$ and $b_0=(1^d)$. For a self-avoiding directed path

$$
P=(v_0=a_0,v_1,\ldots,v_\ell=b_0),
$$

use the weight $w(P)=\prod_{j=0}^{\ell-1}t_{v_{j+1},v_j}$, and write $T_{\mathcal P_d\setminus P}$ for the principal matrix on vertices not in the path. Then

$$
\boxed{
\det(T)\,\gamma_n
=\sum_{P:a_0\leadsto b_0\ \mathrm{simple}}
(-1)^{\ell(P)}w(P)
\det T_{\mathcal P_d\setminus P}.
}
\tag{12}
$$

The empty complementary determinant is one. To prove (12), insert a marked matrix entry $z$ in row $a_0$, column $b_0$. Its coefficient in the determinant is the relevant cofactor. In each permutation using the marked edge $b_0\to a_0$, the remaining part of its cycle is a self-avoiding path $a_0\to b_0$. That cycle contributes sign $(-1)^{\ell(P)}$. Summing the other cycles gives exactly the complementary principal determinant.

Formula (12) retains all coefficients of the actual matrix. Although its edge weights are nonnegative and $\det T>0$, it is not a positive sum. Path lengths have different parities, and positivity of arbitrary complementary principal determinants in this nonorthogonal basis has not been established.

## A first opposite-parity detour resums with the desired sign

Define the chain

$$
\rho_k=(d-k,1^k),\qquad 0\le k\le d-1,
\qquad \mathcal C=\{\rho_0,\ldots,\rho_{d-1}\}.
$$

Its path edges are positive, since each has a positive $r=1$ contribution. Let $P_0$ traverse this chain, and let $P_1$ insert $\mu=(d-2,2)$ between $\lambda=\rho_1$ and $\nu=\rho_2$. The two lengths are $n$ and $n+1$.

A useful row-support fact controls their complementary determinants. For every two-part target $\eta=(a,b)$ with $a,b\ge2$ and $a+b=d$, the row of $e_ae_b$ is supported only on itself and on chain vertices. Its diagonal is one. For $r>0$, the multiplier $e_r[2X]$ must supply either $e_a$ or $e_b$. Supplying both would require $r=d$, which is omitted. If it supplies $e_a$, the remaining $D_a$ output is $e_b$; the only elementary source products that can do this are

$$
e_be_1^a\quad\text{and}\quad e_{b+1}e_1^{a-1}.
$$

The other case exchanges $a,b$. Thus the entire two-part layer outside the chain is an identity block whose off-diagonal incoming entries come only from the chain.

In particular, put $R=\mathcal P_d\setminus(\mathcal C\cup\{\mu\})$. The support fact gives

$$
\det T_{R\cup\{\mu\}}=\det T_R.
\tag{13}
$$

Let $W_0>0$ denote the product of the common chain edges, omitting the edge $\lambda\to\nu$. The two path contributions in (12) therefore add to

$$
\begin{aligned}
&(-1)^n W_0\det T_R\,(v-uw)\\
&\qquad=
\boxed{(-1)^n W_0\det T_R\,
\frac{2(n^2-1)}{n^2(2n-1)}}.
\end{aligned}
\tag{14}
$$

The local factor has the expected positive sign. Equation (14) is a genuine resummation of one opposite-parity detour with the actual coefficients, not a truncation to the $r=1$ operator. It leaves both the other path contributions and the sign of $\det T_R$ unresolved.

## Remaining boundary

The exact finite elimination (5)-(8) is available for a full-term inverse approach. Equation (9) shows why its reduced matrix cannot simply be treated as another positive copy of the original operator. The cofactor formula (12) and positive local cancellation (14) suggest organizing more paths by elementary-factor elimination. A complete sign-preserving resummation, or a positive form controlling the reduced inverse coefficient, is still needed to prove $\gamma_n\ne0$ on the actual diagonal.
