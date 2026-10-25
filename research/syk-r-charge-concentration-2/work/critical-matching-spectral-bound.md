# Critical matching spectral bound

Date: 2026-10-25. Author: Lacia research team.

Status: a proved coefficient-degree vanishing range, awaiting independent review. For every odd $q\ge9$, the critical universal group vanishes through coefficient degree $q+1$, and more generally below the explicit threshold (2). This does not prove all-degree vanishing or RC.

The [unit entry](../ENTRY.md) was reread in full. No finite exterior instance, enumeration, or numerical rank computation is used. The matching reduction is the [universal cycle matching complex](universal-cycle-matching-complex.md). The auxiliary Johnson/Casimir strategy and the obstruction to a central-group-algebra formula already occur in the earlier unit's [matching Laplacian bound](../../syk-r-charge-concentration/msg/matching-laplacian-coefficient-vanishing.md) and [noncentrality theorem](../../syk-r-charge-concentration/msg/matching-laplacian-noncentrality.md). The new result here is the bound in the previously uncovered regime $r=2q-4$, including its complete coefficient-degree range. The proof below works directly on the actual Fischer complex and retains the symmetric coefficient factor.

## Statement

Let $q\ge7$ be odd, and set

$$
N=3q-3,\qquad p=q+1,\qquad r=N-p=2q-4.
$$

For the universal odd form $\eta\in S_1\otimes\Lambda^qV$, where $S=\operatorname{Sym}((\Lambda^qV)^*)$ and $\dim V=N$, write

$$
\mathcal H_{m,p}
=\frac{\ker(\eta\wedge-:S_m\otimes\Lambda^pV\longrightarrow S_{m+1}\otimes\Lambda^{p+q}V)}
{\eta\wedge(S_{m-1}\otimes\Lambda^{p-q}V)}.
\tag{1}
$$

Define

$$
\boxed{
D_q=\frac{2(q-2)(3q^3-28q^2+66q-50)}{q^2(q-1)}
=6q-62+\frac{182(q-1)^2+18}{q^2(q-1)}.
}
\tag{2}
$$

Then

$$
\boxed{\quad 0\le m<D_q\quad\Longrightarrow\quad \mathcal H_{m,q+1}=0.\quad}
\tag{3}
$$

For every odd $q\ge9$ one has $D_q>q+1$. In particular,

$$
\boxed{\qquad \mathcal H_{m,q+1}=0\qquad(0\le m\le q+1,\ q\ge9\text{ odd}).\qquad}
\tag{4}
$$

Equivalently, the matching group $\widetilde H_{m-1}(\mathcal M_q(qm+2q-4);\mathbb C)$ has no Specht constituent of first-row length at most $3q-3$ in the range (3). If $m_*$ denotes the first nonzero universal coefficient degree, the coarse eventual nonvanishing bound in the matching reduction and (3) give $m_*\ge\lceil D_q\rceil$. In particular, $m_*\ge q+2$ for odd $q\ge9$. No improvement over the established buffer range is asserted at $q=7$.

## Actual Fischer operator

Put $W=\Lambda^qV$. The determinant-dual universal strand at coefficient degree $m$ is

$$
\operatorname{Sym}^{m+1}W\otimes\Lambda^{r-q}V
\longrightarrow
\operatorname{Sym}^{m}W\otimes\Lambda^rV
\longrightarrow
\operatorname{Sym}^{m-1}W\otimes\Lambda^{r+q}V.
\tag{5}
$$

Give the exterior basis its standard orthonormal metric and coefficient monomials the Fischer metric $\|x^A\|^2=A!$. Write $\varepsilon_I$ for exterior multiplication by $e_I$ and $\iota_I=\varepsilon_I^*$, where $|I|=q$. The differential and its adjoint are

$$
d=\sum_I\partial_I\varepsilon_I,
\qquad d^*=\sum_Ix_I\iota_I.
$$

The oddness of $q$ gives $d^2=0$. The bosonic relation $\partial_Ix_J=x_J\partial_I+\delta_{IJ}$ gives the exact Laplacian

$$
\Delta=dd^*+d^*d
=\binom rq I+\sum_{I,J}x_J\partial_I\{\varepsilon_I,\iota_J\}.
\tag{6}
$$

Indeed, $\sum_I\varepsilon_I\iota_I=\binom rq I$ on $\Lambda^rV$. Under the usual realization of $\operatorname{Sym}^mW$ inside $W^{\otimes m}$, (6) is

$$
\Delta=\binom rq I+\sum_{a=1}^m T_{a,F},
\qquad
T=\sum_{I,J}|J\rangle\langle I|\otimes\{\varepsilon_I,\iota_J\}
\quad\text{on }W\otimes\Lambda^rV.
\tag{7}
$$

The exterior factor $F$ is shared by all summands. The argument below sums valid operator inequalities; it does not assume that these summands commute.

## Pair spectrum

The exterior Pieri decomposition is multiplicity-free:

$$
\Lambda^qV\otimes\Lambda^rV
=\bigoplus_{k=0}^q\mathbb S_{(2^k,1^{q+r-2k})}V.
\tag{8}
$$

All these summands exist because $q+r=3q-4<N$. On the summand indexed by $k$, the eigenvalue of $T$ is

$$
t_k=\mathbf1_{k=0}\binom{q+r}{q}
+(-1)^{q-k}\binom{r-k}{q-k}.
\tag{9}
$$

Here is a direct normalization check. Write $T=w^*w+A$, where $w$ is exterior multiplication $\Lambda^qV\otimes\Lambda^rV\to\Lambda^{q+r}V$ and $A$ has matrix entries $A_{J,I}=\varepsilon_I\iota_J$. The first term has eigenvalue $\binom{q+r}{q}$ on $k=0$ and zero on the other summands. For the second term, a highest vector in the $k$th summand is the signed shuffle sum

$$
v_k=\sum_{\substack{S\subset L\\|S|=q-k}}
\epsilon(S,L\setminus S)
(u\wedge e_S)\otimes(u\wedge e_{L\setminus S}),
$$

where $u$ is the product of the first $k$ basis vectors, and $L$ consists of the next $q+r-2k$ basis vectors. Fixing an output subset $S_0$, precisely $\binom{r-k}{q-k}$ input subsets $S$ are disjoint from $S_0$ and contribute to that coefficient. Exchanging the two blocks of size $q-k$ contributes the common sign $(-1)^{q-k}$. This proves (9).

Let

$$
\Omega=\sum_{a,b}\rho_{\Lambda^q}(E_{ab})\otimes\rho_{\Lambda^r}(E_{ba}).
$$

Its eigenvalue on the same summand is

$$
\omega_k=-qr+k(q+r-k+1),
\qquad q-\omega_k=(q-k)(r-k+1).
\tag{10}
$$

For example, (10) follows by taking half the difference of quadratic Casimirs, with normalization $C_N(\lambda)=\sum_i\lambda_i(\lambda_i+N+1-2i)$. Thus the sign and normalization agree with the explicit matrix-unit definition of $\Omega$.

## Local inequality

Set

$$
a_q=\frac{\binom{r-2}{q-2}}{(q-2)(r-1)}.
\tag{11}
$$

The essential estimate is

$$
\boxed{\qquad T\ge a_q(\Omega-qI).\qquad}
\tag{12}
$$

The right side is nonpositive on every summand by (10). The $k=0$ eigenvalue in (9) is positive, and all odd $k$ have positive eigenvalues because $q$ is odd. It therefore suffices to check even $k\ge2$:

$$
\frac{\binom{r-k}{q-k}}{(q-k)(r-k+1)}\le a_q.
\tag{13}
$$

Put $t=r-q=q-4\ge3$ and $\ell=q-k$. The left side becomes

$$
R(\ell)=\frac{\binom{t+\ell}{\ell}}{\ell(t+\ell+1)},
\qquad 1\le\ell\le q-2.
$$

It increases with $\ell$. Indeed,

$$
\frac{R(\ell+1)}{R(\ell)}
=\frac{\ell(t+\ell+1)^2}{(\ell+1)^2(t+\ell+2)},
$$

and the numerator minus denominator is

$$
(t-2)\ell^2+(t^2-4)\ell-t-2
=(\ell-1)\bigl((t-2)(\ell+1)+t^2-4\bigr)+t^2-8>0.
$$

Thus its maximum occurs at $\ell=q-2$, which is precisely (11). This proves (12). Equality holds on the $k=2$ pair summand; the estimate is not obtained by replacing every pair by its most negative eigenvalue.

## Global width estimate

Summing (12) in (7) yields

$$
\Delta\ge\binom rq I+a_q\Omega_{\mathrm{tot}}-a_qmqI,
\qquad
\Omega_{\mathrm{tot}}=\sum_{a,b}\rho_{\operatorname{Sym}^mW}(E_{ab})\otimes\rho_{\Lambda^r}(E_{ba}).
\tag{14}
$$

Decompose the coefficient factor into irreducibles $\mathbb S_\lambda V$, retaining all multiplicities. By exterior Pieri, a constituent of $\mathbb S_\lambda V\otimes\Lambda^rV$ is obtained by adding one box in each of $r$ distinct rows $i_1<\cdots<i_r$. The mixed Casimir eigenvalue is

$$
\sum_{t=1}^r(\lambda_{i_t}-i_t+t).
\tag{15}
$$

Since $\lambda_{i_t}\ge0$ and $i_t\le N-r+t$, every term is at least $-(N-r)$. Consequently

$$
\Omega_{\mathrm{tot}}\ge-r(N-r)I.
\tag{16}
$$

This is the finite-dimensional form of the matching first-row bound: sign transposition converts the matching width restriction into the requirement of at most $N$ rows. It applies to the full coefficient space and does not require multiplicity-freeness of $\operatorname{Sym}^mW$.

Combining (14) and (16) proves the actual operator bound

$$
\boxed{\qquad
\Delta\ge\left[\binom rq-a_q\bigl(qm+r(N-r)\bigr)\right]I.
\qquad}
\tag{17}
$$

Strict positivity makes the harmonic subspace zero. The finite-dimensional Hodge identification and the exact determinant-dual strand (5) then give universal cohomology vanishing, including the original ordinary polynomial coefficient convention.

## Critical range

Use

$$
\frac{\binom rq}{\binom{r-2}{q-2}}=\frac{r(r-1)}{q(q-1)},
\qquad N-r=q+1.
$$

The coefficient in (17) is positive exactly when

$$
m<\frac1q\left[\frac{r(q-2)(r-1)^2}{q(q-1)}-r(q+1)\right].
$$

Substitution of $r=2q-4$ gives (2), proving (3). To establish (4) uniformly, put $z=q-9\ge0$. Direct polynomial expansion gives

$$
q^2(q-1)(D_q-q-1)
=5z^4+112z^3+839z^2+2102z+2>0.
\tag{18}
$$

This proves $D_q>q+1$ without a finite-parameter check. Formula (2) also displays the asymptotic cutoff $6q-62+O(q^{-1})$.

## Harmonic pair constraint

Let $P_0^{a,F}$ be the orthogonal projector onto the $k=0$ pair summand $\Lambda^{q+r}V$ for coefficient factor $a$ and the shared exterior factor. The same Fischer normalization gives the exact positive operator identity

$$
\boxed{\qquad
d^*d=\binom{q+r}{q}\sum_{a=1}^mP_0^{a,F}.
\qquad}
\tag{19}
$$

Consequently a harmonic vector satisfies $P_0^{a,F}\psi=0$ for every $a$. The individual pair projectors share the exterior factor and need not commute or preserve the symmetric coefficient subspace separately; positivity of their sum proves the assertion without either assumption. This retains an additional actual compatibility condition but does not by itself strengthen (17). Here $q+r=N-1$, so $d$ and all these projectors vanish on a total Schur constituent of height less than $N-1$: the exterior factor $\Lambda^{N-1}V$ in its target cannot occur at a smaller height.

There is also a height refinement of the Casimir estimate. On a total Schur constituent of height $h$, the selected rows in (15) obey $i_t\le h-r+t$, giving $\Omega_{\mathrm{tot}}\ge-r(h-r)I$ on that constituent. Hence

$$
\boxed{\qquad
\Delta\ge
\left[\binom rq-a_q\bigl(qm+r(h-r)\bigr)\right]I.
\qquad}
\tag{20}
$$

Under sign transposition, $h$ is the first-row length of the matching constituent. A nonzero harmonic constituent must therefore satisfy

$$
h\ge r+\frac{\binom rq/a_q-qm}{r}.
\tag{21}
$$

At the remaining endpoint $q=7$, $m=q-2$, formula (20) has margin at least $16/9$ for every $h\le16$. Thus only matching widths $17$ and $18$ can survive within the required bound $h\le N=18$. These are also precisely the two possible widths on which the pair constraints (19) can be nonzero. No vanishing assertion for those two widths follows here.

## Remaining question

The degree $m=q-2$ proposed in the matching reduction cannot support a width-admissible class for odd $q\ge9$; in fact no such class occurs through $m=q+1$. The new first-degree lower bound is $\lceil D_q\rceil$. The coefficient term $a_qmq$ in (17) still grows with $m$, so this estimate cannot exclude all degrees at fixed $q$. It does not provide a nonzero class at the cutoff, solve the remaining secondary equation, or establish RC. The previously known noncentrality obstruction also remains: an exact scalar class-sum description of the full Laplacian is unavailable, while the coupled Casimir inequality (17) is valid.
