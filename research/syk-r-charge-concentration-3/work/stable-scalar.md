# Boundary scalar of the stable rectangle operator

Date: 2026-10-28. Status: the identities and asymptotic statement below are proved by the displayed arguments; the actual boundary scalar remains unresolved. No finite parameter enumeration or numerical rank certificate is used.

The pinned input at research-atlas-cache commit `3849a09` reduces the first possible finite-variable kernel to

$$
F_n=T_{n,n+1}^{-1}e_{n+1},
\qquad
\gamma_n=F_n[1],
\qquad
T_n=\sum_{r=0}^{n}\binom{2n}{r}^{-1}M_{e_r[2X]}h_r^\perp.
$$

Its established accretivity makes the inverse well-defined. The actual rectangle is injected in degree $n+1$ exactly when $\gamma_n\ne0$. This note gives an exact elementary-generator filtration, a solvable comparison with the conjectured sign, and a fixed-degree asymptotic. None supplies the required diagonal nonvanishing with degree $d=n+1$.

## Dependency

The actual operator and finite-variable identification are in the pinned [rectangle operator](https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09/problem/0039-syk-r-charge-concentration/attempt/20261027-primitive-detection/work/projected-power-rectangle-operator.md). Stable invertibility and the scalar criterion are retained from [parity-sensitive accretivity](https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09/problem/0039-syk-r-charge-concentration/attempt/20261027-primitive-detection/work/parity-sensitive-accretivity.md), especially Section 7. These unchanged claims were used without a new independent review.

Write $D_r=h_r^\perp$ and $d=n+1$. The elementary generators are algebraically independent, so the products $e_\lambda=\prod_i e_{\lambda_i}$ for partitions $\lambda\vdash d$ form a basis of $\Lambda_d$.

## Elementary coefficient and filtration

The appended-variable identity is

$$
D_r f(e_1,e_2,\ldots)
=[z^r]f(e_1+z,e_2+ze_1,e_3+ze_2,\ldots),
\qquad
e_r[2X]=\sum_{i=0}^r e_i e_{r-i}.
\tag{1}
$$

Thus every matrix coefficient of $T_n$ in the elementary-product basis is nonnegative. Its degree-$d$ coefficient of the single generator $e_d$ is particularly simple:

$$
\boxed{[e_d]T_nF=[e_d]F\qquad(F\in\Lambda_d).}
\tag{2}
$$

Here $[e_d]$ means the coefficient in the elementary-product basis. In a term with $r>0$, $D_r$ lowers each selected elementary index by exactly one, and the newly supplied elementary indices from $e_r[2X]$ are at most $r\le d-1$. Starting from any $e_\lambda\ne e_d$, no factor $e_d$ can appear. Starting from $e_d$, only $D_1e_d=e_{d-1}$ survives, and that term becomes a product of two generators. Hence only $r=0$ contributes to the coefficient in (2).

It follows that

$$
\boxed{[e_d]F_n=1,
\qquad
\gamma_n=[e_1^d]F_n.}
\tag{3}
$$

The second equality uses $e_1[1]=1$ and $e_j[1]=0$ for $j>1$. In the ordered decomposition

$$
\Lambda_d=\mathbb C e_d\oplus
\operatorname{span}\{e_\lambda:\lambda\vdash d,\ \ell(\lambda)\ge2\},
$$

the actual matrix consequently has block form

$$
T_n=\begin{pmatrix}1&0\\v&A\end{pmatrix}.
\tag{4}
$$

The block $A$ is invertible because the full $T_n$ is invertible, and

$$
F_n=e_d-A^{-1}v.
\tag{5}
$$

There is also a filtration valid before taking any inverse. Let $\mathcal I_k\subset\Lambda_d$ be the span of elementary products with at least one factor indexed by $k$ or larger. For $k\ge2$, equation (1) gives

$$
\boxed{(T_n-I)\mathcal I_k\subseteq\mathcal I_{k-1}.}
\tag{6}
$$

A selected factor $e_j$, $j\ge k$, either remains $e_j$ or becomes $e_{j-1}$; multiplication by the new factor cannot remove it. In particular, for $B=T_n-I$,

$$
\boxed{(B^j e_d)[1]=0\qquad(0\le j<d-1).}
\tag{7}
$$

This identifies the long transition needed to connect the two boundary coefficients. It is not a convergent Neumann-series assertion at the actual parameter.

## Exact drift comparison

Retain only the identity and $r=1$ terms:

$$
S_m=I+\frac{p_1}{m}\partial_{p_1},\qquad m>0.
\tag{8}
$$

On polynomials its inverse has the positive scaling representation

$$
S_m^{-1}G
=m\int_0^1 t^{m-1}
G(tp_1,p_2,p_3,\ldots)\,dt.
\tag{9}
$$

This holds on every monomial because a $p_1^a$ factor is multiplied by $m/(m+a)$.

At the one-variable specialization, the generating function for the scaled elementary functions is

$$
\sum_{d\ge0}e_d(tp_1,p_2,\ldots)[1]z^d
=(1+z)e^{(t-1)z}.
$$

Therefore, for every integer $d\ge1$,

$$
e_d(tp_1,p_2,\ldots)[1]
=\frac{(t-1)^{d-1}(t+d-1)}{d!}.
\tag{10}
$$

The integrand in (9), after removal of $(-1)^{d-1}$, is positive on $(0,1)$. A beta integral gives the exact coefficient

$$
\boxed{
(S_m^{-1}e_d)[1]
=(-1)^{d-1}
\frac{\Gamma(m+1)}{(m+d)\Gamma(m+d-1)}.
}
\tag{11}
$$

Indeed, equations (9)-(10) give

$$
\frac{(-1)^{d-1}m}{d!}
B(m,d)\left(\frac{m}{m+d}+d-1\right),
$$

which simplifies to (11). At the actual diagonal $m=n$, $d=n+1$, this becomes

$$
\boxed{
(S_n^{-1}e_{n+1})[1]
=(-1)^n\frac{n!}{(2n+1)(2n-1)!}.
}
\tag{12}
$$

Thus the first-order comparison has the conjectured sign for every $n$. The higher terms of $T_n$ are still present in the actual problem.

## Fixed-degree asymptotic

For fixed $d\ge2$ and real $m\ge d-1$, define a coefficient deformation

$$
T_{m,d}^{<d}
=I+\sum_{r=1}^{d-1}\binom{2m}{r}^{-1}M_{e_r[2X]}D_r
\quad\text{on }\Lambda_d.
\tag{13}
$$

At $m=d-1$ this is the actual operator in its first uncertain degree. Near $m=\infty$, its matrix tends to the identity and hence has a rational inverse. Put

$$
\gamma_{m,d}=
\left((T_{m,d}^{<d})^{-1}e_d\right)[1].
$$

Then

$$
\boxed{
\gamma_{m,d}=(-1)^{d-1}m^{-(d-1)}+O_d(m^{-d})
\qquad(m\longrightarrow\infty).
}
\tag{14}
$$

To prove this, use the formal Neumann expansion at $u=1/m=0$. Each $r$-term in (13) has order $u^r$. By (7), at least $d-1$ factors are needed to reach a nonzero evaluation on $e_d$. The unique contribution of total order $u^{d-1}$ therefore uses $d-1$ copies of the $r=1$ term

$$
uL,\qquad L=p_1\partial_{p_1}.
$$

Normal ordering gives $L^{d-1}=p_1^{d-1}\partial_{p_1}^{d-1}$ plus terms with fewer derivatives. Since $\partial_{p_1}^j e_d=e_{d-j}$, all the lower terms vanish at $[1]$, while the displayed term evaluates to one. Its Neumann sign is $(-1)^{d-1}$. This proves (14).

Consequently, for each fixed degree $d$, the deformed scalar is nonzero and has sign $(-1)^{d-1}$ for all sufficiently large $m$. Its numerator is not identically zero as a rational function of $m$. This statement does not control the original diagonal $m=d-1$, where the degree grows with the coefficient parameter.

## Obstruction to direct sign transfer

Nonnegative matrix entries in (1) do not yield a sign theorem for the inverse boundary coefficient. The conjugation $e_\lambda\mapsto(-1)^{d-\ell(\lambda)}e_\lambda$ fails to make all off-diagonal entries nonpositive: the same transition can increase the number of elementary factors by either one or two. For $d=n+1\ge4$, the column $e_{d-1}e_1$ has a positive $e_{d-2}e_1^2$ contribution from the $r=1$ term, which changes factor count by one. The column $e_{d-2}e_2$ has a positive $e_{d-3}e_1^3$ contribution from the $r=2$ term, which changes factor count by two. Both are nonzero off-diagonal transitions. Their conjugated signs are opposite, so this particular M-matrix argument is unavailable.

Likewise, the drift comparison (12) is too small for the existing absolute accretivity bound to transfer its sign. Its magnitude is

$$
\frac{n!}{(2n+1)(2n-1)!},
$$

whereas accretivity bounds the inverse in the ambient positive norm, without controlling the relative error in this boundary matrix coefficient. No relative estimate for replacing $S_n^{-1}$ by $T_n^{-1}$ has been proved here.

The remaining question is a uniform sign or nonvanishing theorem for the specific elementary-basis inverse coefficient in (3), at the actual diagonal. A useful continuation would need either a sign-preserving representation of the full inverse, a relative comparison with (12), or an actual coefficient deformation realizing values covered by (14). Merely varying the formal coefficient parameter does not vary the fixed rectangle map of the RC construction.
