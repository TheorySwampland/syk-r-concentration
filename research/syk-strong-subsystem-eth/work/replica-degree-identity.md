# Replica degree identity

Status: complete finite-dimensional algebra, awaiting independent review. The degree distribution of an exact two-copy zero mode determines the squared Clifford correlation sums through an explicit generating function. Its first two even moments and an exact quartic Gaussian mean generator are computed below. The centered generator remains correlated with its selected zero mode; no iid suppression or strong ETH conclusion is established.

The [entry](../ENTRY.md) and authoritative input were read in full before this independent route. The chiral-kernel viewpoint is related to the [phase-rigidity reduction](phase-rigidity-reduction.md), but the observable here is Clifford degree, not overlap with a fixed source. The [double-commutator boundary](double-commutator.md) is used only to locate the unresolved mean-replacement step.

## Replica map

Write $N=8k+2$, $n=N/2$, $D=2^{n-1}$, and $M=\binom N4$. Use Hermitian Clifford monomials

$$
\Gamma_I=i^{|I|(|I|-1)/2}\prod_{i\in I}\gamma_i.
$$

In particular, $\Gamma_{ab}=i\gamma_a\gamma_b$ and $\Gamma_I=-\prod_{i\in I}\gamma_i$ for quartets. Thus $H=M^{-1/2}\sum_{|I|=4}J_I\Gamma_I$ has exactly the normalization of the input.

There is an antiunitary $\mathsf C$ satisfying

$$
\mathsf C^2=I,\qquad
\mathsf C\gamma_a\mathsf C^{-1}=\gamma_a,\qquad
\mathsf C P\mathsf C^{-1}=-P,\qquad
\mathsf C H\mathsf C^{-1}=H.
\tag{1}
$$

For the specified Jordan–Wigner convention one may take $\mathsf C=(\gamma_1\gamma_3\cdots\gamma_{N-1})K$, where $K$ is coordinatewise complex conjugation. Here $n\equiv1\pmod4$ makes its square positive. The signs in (1) follow directly from the real odd-index and imaginary even-index Majoranas.

The map

$$
\mathcal V:\mathcal H_+\otimes\mathcal H_+
\longrightarrow\operatorname{Hom}(\mathcal H_-,\mathcal H_+),
\qquad
\mathcal V(\psi\otimes\phi)=|\psi\rangle\langle\mathsf C\phi|
\tag{2}
$$

is linear and unitary for the ordinary Hilbert–Schmidt inner product. Under this map,

$$
L:=H\otimes I-I\otimes H
\quad\longleftrightarrow\quad
\operatorname{ad}_H.
\tag{3}
$$

Thus every exact eigenstate gives a normalized zero mode

$$
v_\psi=\psi\otimes\psi,
\qquad Lv_\psi=0.
\tag{4}
$$

The tensor flip anticommutes with $L$, so $L$ maps symmetric tensors to antisymmetric tensors and conversely. On a simple-spectrum realization its symmetric kernel is precisely the span of these $D$ diagonal replicas. None of the identities below requires simplicity; (4) holds for every exact eigenvector.

## Clifford weight enumerator

Put $Q_\psi=|\psi\rangle\langle\mathsf C\psi|$, viewed as a full matrix with its other blocks zero. Let $\Pi_s$ be the full Clifford degree projection and define

$$
w_s(\psi)=\|\Pi_sQ_\psi\|_{\mathrm{HS}}^2,
\qquad
S_r(\psi)=\sum_{|I|=r}|\langle\psi,\Gamma_I\psi\rangle|^2.
\tag{5}
$$

Then $w_s\ge0$ and $\sum_s w_s=1$. More explicitly,

$$
w_s=\frac1{2D}\sum_{|I|=s}
|\langle\mathsf C\psi,\Gamma_I\psi\rangle|^2.
\tag{6}
$$

Parity forces odd $s$ in (6). The form $\langle\mathsf C\phi,\Gamma_I\psi\rangle$ is symmetric for $s\equiv1\pmod4$ and antisymmetric for $s\equiv3\pmod4$, because $\mathsf C\Gamma_I\mathsf C^{-1}=(-1)^{s(s-1)/2}\Gamma_I$. Consequently

$$
w_s=0\qquad\text{unless }s\equiv1\pmod4.
\tag{7}
$$

Complementary grades have equal weight. Individual degree projections need not preserve the single matrix block in (2), but functions of $(s-n)^2$ do; all formulas below are taken in the full Clifford space before this restriction.

The exact generating identity is

$$
\boxed{
\sum_s w_s(1+u)^s(1-u)^{N-s}
=\sum_{\substack{r=0\\r\ \mathrm{even}}}^{N}
(-1)^{r/2}u^r S_r(\psi).
}
\tag{8}
$$

To prove it, let $\mathcal T_a(X)=\gamma_aX\gamma_a$. These commuting self-adjoint involutions have eigenvalue $+1$ on an odd monomial containing $a$ and $-1$ on an odd monomial not containing $a$. The left-hand side is therefore

$$
\left\langle Q_\psi,
\prod_{a=1}^N(I+u\mathcal T_a)Q_\psi
\right\rangle_{\mathrm{HS}}.
$$

For a subset $I$, the corresponding product of conjugations is $X\mapsto\Gamma_IX\Gamma_I$. Its expectation in $Q_\psi$ is zero when $|I|$ is odd, since it exchanges the two off-diagonal parity blocks. For even $|I|=r$, it is

$$
\langle\psi,\Gamma_I\psi\rangle
\langle\mathsf C\psi,\Gamma_I\mathsf C\psi\rangle
=(-1)^{r/2}|\langle\psi,\Gamma_I\psi\rangle|^2.
$$

Expanding the product proves (8) without a distributional assumption on $\psi$.

## Second and fourth degree moment

Write $d=s-n$, $\mu_{2r}=\sum_s d^{2r}w_s$, $C_2=S_2$, and $T_4=S_4$. Substituting $u=\tanh(t/2)$ in (8) gives the moment generating identity

$$
\sum_s w_s e^{t(s-n)}
=\cosh(t/2)^N
\sum_{r\ \mathrm{even}}(-1)^{r/2}
\tanh(t/2)^r S_r.
\tag{9}
$$

Comparing the coefficients of $t^2$ and $t^4$ yields

$$
\boxed{\mu_2=\frac N4-\frac12C_2,}
\tag{10}
$$

$$
\boxed{
\mu_4=\frac{3N^2-2N}{16}
-\frac{3N-4}{4}C_2+\frac32T_4.
}
\tag{11}
$$

There is also a direct Casimir proof of (10). With $T_{ab}=i\gamma_a\gamma_b/2$, the total spin Casimir is

$$
\mathcal C_{\mathrm{tot}}
=\sum_{a<b}(T_{ab}\otimes I+I\otimes T_{ab})^2
=\frac{N(N-1)}4I+\frac12\sum_{a<b}\Gamma_{ab}\otimes\Gamma_{ab}.
\tag{12}
$$

Its eigenvalue on degree $s$ is $s(N-s)=n^2-d^2$. Taking its expectation in $v_\psi$ gives (10). A pure fermionic Gaussian state has $C_2=N/2$, $T_4=N(N-2)/8$, and all its replica degree weight at $s=n$, consistently with both identities.

## Quartic mean generator

Let $F$ be the degree operator with eigenvalue $(s-n)^2$ and define

$$
B_N=\mathbb E_J[L,[L,F]].
$$

The expectation here is an operator expectation taken before choosing any disorder-dependent state. It is diagonal in degree, with the exact value

$$
\boxed{
B_N\big|_s
=\frac{32(N-4)}{3M}\,s(N-s)
\left[(s-n)^2-\frac{N-2}{4}\right]I.
}
\tag{13}
$$

Indeed, commutation with a quartic changes degree only by two. For a normalized degree-$s$ basis monomial, the total squared Gaussian frame weights for the upward and downward transitions are

$$
r_+(s)=\frac4M s\binom{N-s}{3},
\qquad
r_-(s)=\frac4M\binom s3(N-s).
\tag{14}
$$

Distinct coefficient directions are orthogonal under the Gaussian expectation. Hence the mean double commutator for a diagonal degree function $f$ is

$$
2r_+(s)[f(s)-f(s+2)]
+2r_-(s)[f(s)-f(s-2)].
$$

Using $f(s)=(s-n)^2$ and simplifying gives (13). This computation retains the finite-$N$ coefficient exactly.

Although (13) changes sign across degrees, its expectation in every diagonal replica is nonpositive. Substitution of (10)–(11) gives

$$
\boxed{
\langle v_\psi,B_Nv_\psi\rangle
=-\ell_{2,N}C_2(\psi)
-\frac{16(N-4)}M T_4(\psi),
\qquad
\ell_{2,N}=\frac{32(N-4)}{N(N-1)}.
}
\tag{15}
$$

For a direct check of this positivity structure, set $\mathcal B=\sum_{a<b}\Gamma_{ab}\otimes\Gamma_{ab}$, so $F=n^2-\mathcal C_{\mathrm{tot}}$ and (12) applies. The mean one-copy double commutator obeys $\mathbb E[H,[H,\Gamma_{ab}]]=\ell_{2,N}\Gamma_{ab}$. The cross-copy term in $\mathbb E[L,[L,\mathcal B]]$ is a sum of squares of the imaginary numbers $\langle[\Gamma_I,\Gamma_{ab}]\rangle$, with the opposite sign from the square. Its magnitude is fixed by the exterior fourth-power Casimir $4(N-4)$. Consequently

$$
\langle v_\psi,\mathbb E[L,[L,\mathcal B]]v_\psi\rangle
=2\ell_{2,N}C_2(\psi)+\frac{32(N-4)}M T_4(\psi),
$$

which is equivalent to (15).

## Exact kernel remainder

Define the centered second-chaos operator

$$
R_N(J)=[L(J),[L(J),F]]-B_N.
\tag{16}
$$

For every exact eigenstate, (4) makes the expectation of the realized double commutator zero. Therefore

$$
\boxed{
\langle v_\psi,R_N(J)v_\psi\rangle
=\ell_{2,N}C_2(\psi)
+\frac{16(N-4)}M T_4(\psi)\ge0.
}
\tag{17}
$$

This is an exact weighted zero-mode sum rule. It is valid for an adaptively selected eigenstate and does not differentiate an eigenprojector or divide by an energy gap. The ensemble mean of $R_N$ is zero as an operator, but the left-hand side of (17) is nonnegative on all the selected diagonal replicas. Thus centering cannot be moved through that selection.

For example, an estimate

$$
\sup_{\psi\in\mathcal E_N}
\langle v_\psi,R_N(J)v_\psi\rangle=o_{\mathbb P}(1)
\tag{18}
$$

would imply $\sup_{\psi\in\mathcal E_N}C_2(\psi)=o_{\mathbb P}(N)$, since $N\ell_{2,N}\to32$. No estimate (18) is proved here. The fixed-observable second-chaos calculation in [double-commutator.md](double-commutator.md) already explains why an unqualified replacement by the Gaussian mean is unsafe; it is not by itself an operator-norm analysis of the different replica remainder (16).

Even the covariance-norm consequence of (18) must not be identified with the requested maximum of a fixed local diagonal. The exponentially large eigenstate family can have differently oriented correlation tensors; a separate uniform orientation or common-envelope argument is still required. Higher local Clifford degrees require further information as well. Formula (8) supplies an exact way to express all of their squared correlation sums as replica degree data, but it supplies no concentration for that data.

The forward target exposed here is a quantitative estimate for the centered generator on its actual diagonal kernel, or an equivalent iid estimate for the degree distribution of those kernel vectors. The protected kernel dimension, Spin symmetry, and positivity of the Gaussian coefficient covariance alone do not provide it.
