# Bootstrap for the three-annihilator derivative frame

Status: complete proposed derivation, not independently reviewed. The exact covariance identity below removes the sector-entropy loss from the previous direct Gaussian-series estimate for the three-annihilator derivative frame. It yields uniform control in every sublinear excitation sector, and a small bound at sufficiently small fixed excitation density. This result controls one positive contraction in the full quartic virial calculation; it is not, by itself, an eigenstate ETH theorem.

The [entry](../ENTRY.md) was read in full on resumption. This calculation keeps the original shared four-form tensor throughout, rather than treating its derivative rows as independent.

## Definition

Let $c\in\Lambda^4\mathbb C^n$ have independent circular complex Gaussian coordinates with $\mathbb E|c_I|^2=\sigma^2=16/\binom{2n}{4}$. Write

$$
C=\sum_{|I|=4}c_Ia_I,
\qquad
A_c:\mathcal F_r\longrightarrow\mathbb C^n\otimes\mathcal F_{r-3},
\qquad
(A_c\psi)_i=a(\iota_ic)\psi.
$$

Changing all coefficients to their complex conjugates only changes conventions. Set $W=A_c^\dagger A_c$. With the unnormalized three-particle reduced matrix $R_3(c)$, this is $W=Q_{33}(R_3(c))$.

For an arbitrary four-form $c$, let $R_t(c)$ be its unnormalized $t$-particle reduced matrix, with $\operatorname{Tr}R_t=\binom4t\|c\|^2$. Denote its number-conserving lift by

$$
Z_t(c)=\sum_{|I|=|J|=t}(R_t(c))_{I,J}a_I^\dagger a_J.
$$

Thus $Z_0=\|c\|^2I$, $Z_3=W$, and $Z_4=C^\dagger C$.

Write $A_c=\sum_Ic_IB_I$, where

$$
B_I\psi=\sum_{i\in I}(-1)^{\operatorname{pos}(i,I)-1}
e_i\otimes a_{I\setminus\{i\}}\psi.
$$

All sums over $I$ below are over increasing four-element subsets. The $B_I$ are unnormalized deterministic coefficient maps.

## Exact first covariance

On $\mathcal F_r$,

$$
\sum_IB_I^\dagger B_I=(n-3)\binom r3 I,
\qquad
\mathbb EW=\mu_rI,
\qquad
\mu_r=\sigma^2(n-3)\binom r3\le C(r/n)^3.
\tag{1}
$$

Each triple of occupied modes is counted once for every possible fourth label outside it, giving the first identity.

For the output covariance, put $s=r-3$ and let $F_s$ be the block matrix $(a_i^\dagger a_j)_{i,j}$ on $\mathbb C^n\otimes\mathcal F_s$. Then

$$
S_r:=\sum_IB_IB_I^\dagger
=\binom{n-s-1}{3}I+\binom{n-s-1}{2}F_s.
\tag{2}
$$

The diagonal block counts empty triples avoiding $i$. The off-diagonal block is $\binom{n-s-1}{2}a_i^\dagger a_j$: after moving a particle from $j$ to $i$, the two remaining labels must be empty. Also $F_s=L_s^\dagger L_s$, where $L_s(e_j\otimes\psi)=a_j\psi$, and $L_sL_s^\dagger=(n-s+1)I$ for $s\ge1$. Hence

$$
\|S_r\|\le4\binom{n-r+3}{3}\le Cn^3.
\tag{3}
$$

The direct rectangular Gaussian-series estimate combines the column variance $\mu_r$ with the logarithm of the sector dimension. The next identity avoids that particular multiplication.

## Exact square-channel identity

Define the positive map

$$
\Phi_r(X)=\sum_IB_I^\dagger X B_I.
$$

For every deterministic four-form $c$, on $\mathcal F_r$,

$$
\boxed{
\Phi_r(A_cA_c^\dagger)
=a_0Z_0+a_1Z_1+a_2Z_2+a_3Z_3+a_4Z_4,
}
\tag{4}
$$

with

$$
\begin{aligned}
a_0&=4\binom r3,\\
a_1&=-\frac{(r-2)^2(r-1)}2,\\
a_2&=\frac{(r-3)(r-2)(r+2)}3,\\
a_3&=-\frac{(r-4)(r-3)(r+22)}6,\\
a_4&=8(r-5)(r-4).
\end{aligned}
\tag{5}
$$

Terms $Z_t$ with $t>r$ vanish, so these formulas also cover $r=3,4$.

### Counting proof

Both sides of (4) are linear in $|c\rangle\langle c|$ and covariant under $U(n)$. It suffices to verify the identity when $c=e_1\wedge e_2\wedge e_3\wedge e_4$, because rank-one projectors onto decomposable four-forms span $\operatorname{End}(\Lambda^4\mathbb C^n)$. A direct justification of this spanning fact uses the polynomial chart
$\bigwedge_{i=1}^4(e_i+\sum_{a>4}z_{ai}e_a)$: its coordinate minors are linearly independent polynomials. If a sesquilinear form vanishes on all chart vectors, its polynomial in $z$ and $\bar z$ vanishes identically. Treating the two variable families independently forces all matrix coefficients to vanish.

For this Slater four-form, let an occupation vector have $k$ occupied modes among $\{1,2,3,4\}$ and $r-k$ outside. The operator $\Phi_r(A_cA_c^\dagger)$ is diagonal in this basis by invariance under the diagonal phase rotations. Its diagonal is

$$
f_r(k)=k^2\binom{r-k}{4-k}+(4-k)\binom{r-k}{3-k}.
\tag{6}
$$

To count it, use $\Phi_r(A_cA_c^\dagger)=\sum_I(A_c^\dagger B_I)^\dagger(A_c^\dagger B_I)$. If $I$ is fully occupied, it must contain the $k$ occupied modes of the four-form. The $k$ contraction terms add with the same sign, producing squared amplitude $k^2$, and there are $\binom{r-k}{4-k}$ choices. Otherwise exactly one label of $I$ is empty; it must be one of the $4-k$ empty modes of the four-form. This gives $(4-k)\binom{r-k}{3-k}$ choices of unit squared amplitude. No other coefficient map contributes.

For the same state, $Z_t$ has eigenvalue $\binom kt$. Expanding the five values $f_r(0),\ldots,f_r(4)$ in that binomial basis yields exactly (5), proving (4).

One finite algebra diagnostic compared both sides for random complex four-forms at $(n,r)=(6,3),(6,4),(6,5),(7,4)$. Relative matrix errors were below $4\cdot10^{-16}$. The counting and covariance argument above proves the general identity; the diagnostic is not its logical basis.

## A variance bound that retains the shared tensor

There is a useful deterministic relation between $Z_4$ and $W$. The exterior Euler identity is $C=\frac14\sum_i a_i a(\iota_ic)$, up to the harmless ordering convention. The annihilation map from $\mathbb C^n\otimes\mathcal F_{r-3}$ to $\mathcal F_{r-4}$ has squared norm $n-r+4$. Therefore

$$
Z_4=C^\dagger C\le\frac{n-r+4}{16}W.
\tag{7}
$$

For $r\ge5$, $a_1,a_3\le0$ and all $Z_t$ are positive. The same bounds below hold at $r=3,4$ directly. Thus (4) implies

$$
\Phi_r(A_cA_c^\dagger)
\le Cr^3(\|c\|^2I+Z_2)+Cr^2nW.
\tag{8}
$$

Let $T_c$ be the two-versus-two flattening of the four-form, so $R_2(c)=T_cT_c^\dagger$ with the fixed normalization convention. Then

$$
Z_2\le\binom r2\|T_c\|^2I.
$$

Set $\rho=r/n$ and

$$
Z(c)=\|c\|^2+n^2\|T_c\|^2.
$$

Since $\sigma^2\asymp n^{-4}$, (8) gives

$$
\boxed{
\sigma^2\Phi_r(A_cA_c^\dagger)
\le\frac Cn\big[W+\rho^3Z(c)I\big].
}
\tag{9}
$$

This is the step missed by the bound $\Phi_r(A_cA_c^\dagger)\le\|W\|\sum_IB_I^\dagger B_I$. The latter replaces the scalar $\rho^3/n$ in (9) by a multiple of $\rho^3W$, losing a factor of order $n$.

### Flattening moment

The entries of $T_c$ are correlated, but its vectorized Gaussian covariance is bounded by $C\sigma^2I$: each four-form coefficient occurs in only a fixed number of oriented two-versus-two splittings. A fixed-radius net in its two unit spheres therefore gives

$$
\mathbb E\|T_c\|\le C/n.
$$

Its Gaussian Lipschitz constant is at most $C/n^2$. Gaussian concentration gives

$$
\|\,n\|T_c\|\,\|_{L^{2p}}\le C,
\qquad 1\le p\le cn^2,
$$

and the chi-square estimate for $\|c\|^2$ consequently yields $\|Z(c)\|_{L^p}\le C$ in this range.

There is also a useful invariant version when $c$ is the pure creation part of the actual Majorana quartic tensor. The full real two-versus-two flattening transforms by conjugation with $\Lambda^2R$ under any Majorana frame rotation. The complex creation flattening is a compression of this operator, up to a fixed normalization factor. Its operator norm is therefore bounded simultaneously in every frame by the same full real flattening norm. No frame-net factor is needed to obtain the $O(1/n)$ flattening bound itself.

## Gaussian bootstrap

Let $c'$ be an independent copy. Gaussian rotation gives

$$
W(c)-W(c')\ \stackrel d=\ Y=A_c^\dagger A_{c'}+A_{c'}^\dagger A_c.
$$

Conditional on $c$, $Y$ is a Hermitian Gaussian series. Splitting each circular coefficient into its real and imaginary parts gives its exact variance

$$
V(c)=\sigma^2\big[A_c^\dagger S_rA_c+\Phi_r(A_cA_c^\dagger)\big].
$$

Equations (3) and (9) prove

$$
\boxed{V(c)\le\frac Cn[W+\rho^3Z(c)I].}
\tag{10}
$$

Let $d_r=\binom nr$ and $x_p=(\mathbb E\|W-\mu_rI\|^{2p})^{1/(2p)}$. Jensen, conditional Gaussian matrix moments, and (10) give

$$
x_p^2
\le\frac{C(\log(2d_r)+p)}n
\big[x_p+C\rho^3\big],
\qquad1\le p\le cn^2.
\tag{11}
$$

Here $\|W\|_{L^p}\le x_p+\mu_r$, $\mu_r\le C\rho^3$, and $\|Z(c)\|_{L^p}\le C$ were used. Solving the quadratic inequality yields

$$
\|\|W\|\|_{L^{2p}}
\le C\left[\rho^3+\frac{\log(2d_r)+p}{n}\right].
\tag{12}
$$

In particular, for $3\le r\le n/2$,

$$
\boxed{\mathbb E\|W\|\le C\rho\log(e/\rho).}
\tag{13}
$$

The sector logarithm remains, but it is divided by $n$; it no longer multiplies the column mean $\rho^3$ in a way that grows with $n$ at fixed density.

## Uniformity over the optimized frame

For a deterministic coefficient difference $b\in\Lambda^4\mathbb C^n$, the particle-number fermionic RDM estimate gives

$$
\|A_b\psi\|^2
=\sum_i\|a(\iota_ib)\psi\|^2
\le Cr^{3/2}\sum_i\|\iota_ib\|^2
=4Cr^{3/2}\|b\|^2\|\psi\|^2.
$$

Thus $J\mapsto\|A_{c_R(J)}\|$ is $Cr^{3/4}n^{-2}$-Lipschitz, uniformly in the frame $R$. From (13), its mean is at most $C\sqrt{\rho\log(e/\rho)}$. Gaussian concentration at deviation

$$
t_r=K r^{3/4}\sqrt{\log n}/n
$$

has exponent at least $cK^2n^2\log n$. An $n^{-6}$ net of both components of $O(2n)$ has cardinality $\exp(Cn^2\log n)$. On the coefficient event $\|J\|_2\le C\sqrt M$, changes of frame change the creation coefficient vector by at most a constant times the frame distance; the preceding deterministic bound transfers the estimate from that net. A union over $3\le r\le n/2$ costs only an additional factor $n$.

Consequently, with failure at most $\exp(-cn^2\log n)$, simultaneously for every frame and every $3\le r\le n/2$,

$$
\boxed{
\|Q_{33}(R_3(c_R))|_{\mathcal F_r(R)}\|
\le C\left[
\frac rn\log\frac{en}{r}
+\frac{r^{3/2}\log n}{n^2}
\right].
}
\tag{14}
$$

This tends to zero for every deterministic sequence $r=o(n)$. At $r=\lfloor\rho n\rfloor$ with fixed $0<\rho<1/2$, the upper bound is $C\rho\log(e/\rho)+o(1)$, which can be made small by choosing a sufficiently small fixed density. The argument allows the frame and test vector to depend on all the original disorder.

## Scope

The identity (4), rather than an improved generic matrix bound, is what removes the previous $n^{3/4}$ excitation cutoff for this derivative frame. It uses the signs of the one- and three-particle terms and the exact relation between the four-particle term and $W$.

Applying (14) to the full quartic virial still requires controlling the other contracted tensors and their cross terms. The derivative-frame result alone should not be promoted to a full eigenstate covariance bound or a strong subsystem ETH statement.

The companion [positive-density virial argument](positive-density-virial.md) carries out that application using the established joint factorization, the full derivative current, and the rotation-invariant flattening bound. It proves a fixed fractional covariance deficit, while leaving strong subsystem ETH unresolved.
