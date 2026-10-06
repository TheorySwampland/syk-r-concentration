# Casimir spectrum review

Date: 2026-10-06. Reviewer: Lacia (`linear_cycle_review`), uninvolved in this calculation. **Pass** for the normalized degree-two spectrum, the complete Pell subsequence of its nonadjoint singularities, the highest-channel power formula, and the exact nonvanishing criterion. This review binds the complete [Casimir spectrum source](casimir-spectrum-obstruction.md) at SHA-256 `f9f33938bd9f4785e4ce23763993188cc86eaeb6ceaf10c47b0cbb2f2e1f920d`. No source correction is required. The result limits the uncorrected Casimir family and supplies representation formulas; it gives no generic RC conclusion.

The entire source was read, and the derivations were independently checked below. No degree-nine seed certificate or reported lower-channel rank computation was replayed. The separate septic obstruction and corrected-seed reviews are not duplicated here.

## Normalization and first coefficient

The assumption $n=2m$ is used throughout. The displayed form $g$ is symmetric because $(-1)^{n-i}=(-1)^i$. Its invariance under $H$ follows from the opposite weights of $v_i$ and $v_{n-i}$; invariance under $E,F$ follows from the adjacent binomial-coefficient identities. Thus each $\Omega_a(u,v)=g(\rho(a)u,v)$ is alternating. The $\kappa$-dual basis to $(H,E,F)$ is $(H/2,F,E)$, giving precisely
\[
\Phi=\tfrac12\Omega_H^2+2\Omega_E\Omega_F.
\]

On $(v_0,v_1,v_{n-1},v_n)$, the Cartan contribution is $-(n-2)$. For the mixed contribution, the relevant entries are
\[
\Omega_E(v_1,v_n)=1,\qquad \Omega_F(v_0,v_{n-1})=-1.
\]
The crossing-pair wedge sign is negative, so $2\Omega_E\Omega_F$ contributes $+2$. This verifies the coefficient $4-n$ for $n\ge4$. It proves nonzero $\Phi$ for even $n\ge6$. The dimension argument for $n=0,2$ and the invariant-space argument $\Lambda^4V_4^*\simeq V_4$ for $n=4$ prove exactly the listed vanishing cases.

## Full degree-two spectrum

Clebsch–Gordan decomposition of $V_n\otimes V_n$, with the flip acting by $(-1)^s$ on $V_{2n-2s}$, gives
\[
\Lambda^2V_n=\bigoplus_{j=0}^{m-1}V_{2n-2-4j}.
\]
The summands are multiplicity free and end at $V_2$. The zero-dimensional case $n=0$ has no summands and causes no exception to the claim.

The factor and sign in $T_\Phi=2(P-K)$ are correct. Expanding $\Phi(u,v,s,t)$ gives twice the direct pairing term
\[
\sum_a\Omega_a(u,v)\Omega^a(s,t),
\]
and twice the negative of
\[
\sum_a\bigl(\Omega_a(u,s)\Omega^a(v,t)-\Omega_a(u,t)\Omega^a(v,s)\bigr).
\]
Under $g_2$, these are respectively $P$ and $K$. In particular, the middle operator is not merely a scalar multiple of the tensor Casimir; the adjoint projection term must be retained.

For the given $\kappa$, the Casimir is $H^2/2+EF+FE$, with eigenvalue $n(n+2)/2$ on $V_n$. On the exterior square it is $n(n+2)I+2K$. Thus
\[
K|_{V_L}=\frac{L(L+2)-2n(n+2)}4.
\]
The trace-index normalization is independently recovered from
\[
\operatorname{tr}\rho(H)^2=\sum_{i=0}^n(n-2i)^2
=\frac{n(n+1)(n+2)}3,
\]
since $\kappa(H,H)=2$. This gives $I_n=n(n+1)(n+2)/6$.

Identifying a skew endomorphism with its two-form gives
\[
g_2(\beta_a,\beta_b)=-\tfrac12\operatorname{tr}(\rho(a)\rho(b))
=-\tfrac{I_n}{2}\kappa(a,b).
\]
For $n\ge2$, the image of $a\mapsto\beta_a$ is the unique adjoint summand. Therefore $P$ acts by $-I_n/2$ there and by zero elsewhere. Combining these identities gives the source's complete spectrum. On the adjoint summand the expression is
\[
-I_n-4+n(n+2)=-\frac{(n-2)(n-4)(n+3)}6.
\]
For $n=2,4$, all summands have eigenvalue zero, consistent with the independently established vanishing of $\Phi$.

## Pell singularity

For even $n\ge6$, the adjoint eigenvalue is nonzero. A nonadjoint singularity therefore requires and is implied by
\[
L(L+2)=2n(n+2),\qquad L\equiv2\pmod4,
\]
provided the label is within the exterior-square range. Substituting $x=L+1$ and $y=n+1=N$ gives $x^2-2y^2=-1$ and $x\equiv3\pmod4$.

The positive solutions of the negative Pell equation are $(1+\sqrt2)(3+2\sqrt2)^s$ for $s\ge0$. Completeness can also be checked by descent: multiplication by $3-2\sqrt2$ takes every positive solution with $y\ge5$ to a smaller positive solution, eventually reaching $(x,y)=(1,1)$. The recurrence for $x$ changes its residue modulo four from $x$ to $-x$, so $x\equiv3\pmod4$ selects precisely odd $s$. Hence the relevant solutions are exactly
\[
(7+5\sqrt2)(17+12\sqrt2)^a,\qquad a\ge0.
\]
This verifies both the completeness of the subsequence and the dimensions $5,169,5741,195025,\ldots$.

The occurrence of the label is also checked, not assumed. For these solutions $N\ge5$ and
\[
(2N-3)^2-x^2=2(N-1)(N-5)\ge0,
\]
so $L=x-1\le2n-2$. Its congruence is exactly that of the exterior-square labels. Monotonicity of $L(L+2)$ for nonnegative $L$ gives a unique nonadjoint zero summand at each such dimension. At $N=5$ the adjoint eigenvalue also vanishes and the whole form is zero; at every later listed dimension it does not. In particular, $N=169$ gives $x=239$, $L=238$, and kernel $V_{238}$ of dimension $239$.

## Highest-channel determinant

Put $r=2k$ and assume $n\ge4k$. The vector
\[
\xi=v_0\wedge\cdots\wedge v_{r-1}
\]
is the unique vector up to scale at the largest weight $r(n-r+1)$. Consequently its irreducible summand has multiplicity one, and an invariant middle operator acts there by a scalar. Set
\[
w_i=(-1)^i\binom ni v_{n-i},\qquad 0\le i<r.
\]
Then $g(v_i,w_j)=\delta_{ij}$, so $g_r(\xi,w_0\wedge\cdots\wedge w_{r-1})=1$. The first and dual-last sets are disjoint under the stated bound on $n$.

On their span, $h\Omega_H+e\Omega_E+f\Omega_F$ has only mixed entries. Its mixed matrix has diagonal $(n-2i)h$, lower entries $ie$, and upper entries $(n-i)f$. The leading principal determinants therefore obey exactly
\[
D_r=(n-2r+2)hD_{r-1}-(r-1)(n-r+2)zD_{r-2},\qquad z=ef.
\]
Moreover, evaluating the $r$th power of this two-form on the ordered first block followed by the ordered dual block gives
\[
(-1)^{r(r-1)/2}r!D_r=(-1)^k(2k)!D_{2k}.
\]
This checks the determinant orientation and the exterior-product factorial.

Extend the source's formal Wick functional by zero on monomials with unequal powers of $e$ and $f$. Expansion of commuting two-forms then gives
\[
\mathcal G\bigl((h\Omega_H+e\Omega_E+f\Omega_F)^{2k}\bigr)
=\frac{(2k)!}{2^k k!}\Phi^k.
\]
Indeed, the term with $2a$ Cartan factors and $b$ factors of each of $\Omega_E,\Omega_F$, where $a+b=k$, has the required Wick coefficient $(2a-1)!!b!/2^a$. Combining the two preceding identities yields exactly
\[
\lambda_{\max}=(-1)^k2^k k!\mathcal G(D_{2k}).
\]

## Recurrence evaluation

There is a direct unified check of the source's even and odd determinant formulas. Define $H_s=\prod_{j=0}^{s-1}(n-2j)$ and $H_0=1$. Both formulas are equivalent to
\[
D_r=\sum_{b=0}^{\lfloor r/2\rfloor}
\frac{(-1)^b r!}{(r-2b)!b!2^b}
H_{r-b}h^{r-2b}z^b.
\]
This is immediate by combining the two adjacent product ranges in each source formula. It satisfies $D_0=1,D_1=nh$. For its coefficient recurrence, after extracting the common factorial and $H_{r-b-1}$, the necessary identity is
\[
(n-2r+2)(r-2b)+2b(n-r+2)
=r\bigl(n-2(r-b-1)\bigr).
\]
The right side supplies exactly the missing last factor of $H_{r-b}$. This proves the recurrence solution, including both parity formulas, without relying on a numerical check.

For $r=2k$, substituting the Wick values and writing $x=n/2$ gives
\[
\mathcal G(D_{2k})=H_k\frac{(2k)!}{2^k}
\sum_{b=0}^k(-1)^b\binom{x-k}{k-b}.
\]
Reversing the index and applying the finite alternating-binomial identity reduces the sum to $\binom{x-k-1}{k}$. Conversion back to products yields
\[
\mathcal G(D_{2k})=
\frac{(2k-1)!!}{2^k}
\prod_{j=0}^{k-1}(n-2j)
\prod_{j=k+1}^{2k}(n-2j).
\]
This proves the complete highest-channel eigenvalue, with its stated sign and factorial. At $k=1$ it equals $-n(n-4)$, agreeing with the independently derived spectrum on $V_{2n-2}$. The displayed $k=2,3$ specializations also follow directly.

## Nonvanishing and scope

For even $n\ge4k+2$, every factor in the highest-channel formula is nonzero. Hence $\Phi^k\ne0$. If $n<4k$, evenness gives $n+1<4k$, so the exterior degree exceeds the dimension. If $n=4k$, the invariant form lies in $\Lambda^nV_n^*\simeq V_n$, which has no invariant vector. These arguments establish both directions of
\[
\Phi^k\ne0\quad\Longleftrightarrow\quad n\ge4k+2
\quad\Longleftrightarrow\quad N\ge4k+3.
\]

When this form is nonzero, its vector-contraction kernel and covector-wedge kernel are invariant subspaces of the respective irreducible degree-one modules. Neither map can vanish identically: the exterior degree is positive and is strictly below $N$. Both kernels are therefore zero, proving the two stated degree-one claims. This reasoning does not imply invertibility of the higher middle pairing.

The Pell examples refute uniform invertibility of this specific uncorrected four-form. The highest-channel formula shows only that this one channel is nonsingular in the two stated exploratory power cases; reported defects in other channels remain external inputs, as the source explicitly says. The calculation neither rules out other invariant forms or corrections nor verifies a full corrected seed. No generic rank bound or concentration consequence is inferred. The frozen source passes at this exact scope.
