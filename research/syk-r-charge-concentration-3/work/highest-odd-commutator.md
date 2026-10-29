# The odd normalization commutator and its required pole correction

Date: 2026-10-28. Status: the exact commutator kernel, its full scalar pairing, its highest-source covariance, and the uniform pole calculation below are proved. The contracted commutator family is not identified with the specified source-tail defect. No finite parameter instance or numerical rank was used.

The unit entry was reread in full. The genuine highest-source conditions and complete opposite-weight multiplier test are those of [highest-vector-pairing.md](highest-vector-pairing.md). The scalar level input is the one established in [rectangle-conormal-closure.md](rectangle-conormal-closure.md). The commutator kernel was derived concurrently with the parent research branch; it is retained here with its exact operator and proof.

## The actual odd commutator

Let $n\ge2$, $N=n+1$, and retain

$$
R=\mathbb C[a_0,\ldots,a_n],\qquad
S=\mathbb C[B_0,\ldots,B_{2n}],\qquad
\alpha(B_r)=b_r=\sum_{i+j=r}a_i a_j.
$$

The degree-n map $\alpha_n:S_n\to R_{2n}$ is the actual square-power isomorphism. Put $I=\ker\alpha$ and $A_{n-1}=\alpha_{n-1}(S_{n-1})$.

For $g\in R_{2n-1}$, define

$$
\boxed{\mathsf C(g)=B_0\alpha_n^{-1}(a_1g)
-\frac{B_1}{2}\alpha_n^{-1}(a_0g)\in S_N.}
\tag{1}
$$

Since $b_0=a_0^2$ and $b_1=2a_0a_1$, substitution gives $\alpha_N(\mathsf C(g))=0$. Thus (1) takes values in the actual first equation space $I_N$.

**Theorem.**

$$
\boxed{\ker\mathsf C=a_0A_{n-1}.}
\tag{2}
$$

**Proof.** If $\mathsf C(g)=0$, coprimality of $B_0$ and $B_1$ in the polynomial ring S gives

$$
\alpha_n^{-1}(a_0g)=B_0K,\qquad
\alpha_n^{-1}(a_1g)=\frac{B_1}{2}K
$$

for one $K\in S_{n-1}$. Pullback of the first equality and cancellation of $a_0$ give $g=a_0\alpha_{n-1}(K)$. Conversely, this form of g makes the two terms in (1) equal, by multiplicativity and the unique degree-n inverse. $\square$

The map therefore retains exactly the quotient $R_{2n-1}/a_0A_{n-1}$. It is not the zero map merely because every output is a square-locus equation.

## A faithful complete scalar pairing

**Theorem.** The bilinear family

$$
(u,f)\longmapsto\mathsf C(uf),\qquad
u\in R_{n-1},\quad f\in R_n,
$$

has zero common radical in its second argument:

$$
\boxed{\mathsf C(uf)=0\text{ for every }u\in R_{n-1}
\quad\Longrightarrow\quad f=0.}
\tag{3}
$$

**Proof.** By (2), $uf\in a_0A_{n-1}$ for every u. Choosing one u coprime to $a_0$ first gives $f=a_0v$, with $v\in R_{n-1}$. Cancellation then gives $uv\in A_{n-1}$ for all $u\in R_{n-1}$.

The accepted square-power resolution makes $R/J^{n-1}$ level with socle degree $2n-2$, where $J=(b_0,\ldots,b_{2n})$. A nonzero v survives in this quotient, since $J^{n-1}$ starts in degree $2n-2$. Its generated submodule contains a nonzero socle element, necessarily in degree $2n-2$. Thus some multiplier of degree $n-1$ has nonzero product with v modulo $J^{n-1}$, a contradiction. $\square$

This theorem is for the complete scalar family. The row-contracted family below is different; (3) does not allow its coefficients to be read separately.

## Highest-source covariance and the contracted family

Let f be a genuine highest source, so

$$
\mathsf L_a^{n+1}f=0,\qquad
a_n\mid(\mathsf L_a+\mathsf U_a)f,
$$

and write its actual row coefficients as

$$
c_r=\frac{(-1)^r\mathsf L_a^rf}{(2n)_{\underline r}}.
$$

Use

$$
\mathsf L_a=\sum_{j=1}^{n}(n-j+1)a_{j-1}\partial_{a_j},\qquad
\mathsf L_B=\sum_{r=1}^{2n}(2n-r+1)B_{r-1}\partial_{B_r}.
$$

The commutator intertwines these actions exactly:

$$
\boxed{\mathsf L_B\mathsf C(g)=\mathsf C(\mathsf L_ag).}
\tag{4}
$$

Indeed, differentiation of $a_1g$ supplies $n a_0g$, while differentiation of the explicit $B_1/2$ supplies $nB_0$. These terms cancel, and the remaining terms are precisely the right side of (4).

For $u\in R_{n-1}$, put

$$
\boxed{\mathsf S_u(f)=\sum_{r=0}^{n}B_r\mathsf C(uc_r).}
\tag{5}
$$

The relation with the original lifts is literal:

$$
\boxed{\mathsf S_u(f)
=B_0\Theta_{a_1u}(Q)-\frac{B_1}{2}\Theta_{a_0u}(Q).}
\tag{6}
$$

Both multipliers on the right have degree n. Thus all original lifts vanishing forces the entire family (5) to vanish.

Moreover,

$$
\boxed{\mathsf L_B\mathsf S_u(f)=\mathsf S_{\mathsf L_au}(f).}
\tag{7}
$$

To prove this, use (4) and

$$
\mathsf L_ac_r=-(2n-r)c_{r+1},\qquad \mathsf L_ac_n=0.
$$

The terms from the derivative of the explicit $B_r$ cancel these next-row terms exactly. All coefficient dependence in u remains. Finite-dimensional $\mathfrak{sl}_2$ decomposition consequently allows the full u-family to be tested on $R_{n-1}\cap\ker\mathsf D_a$, just as for the original full multiplier reduction. This does not turn (5) into the scalar family (3).

If (5) vanishes, its coefficient vector is an actual linear syzygy among the minimal equations:

$$
Z_u=\sum_{r=0}^{n}\mathsf C(uc_r)e_r,
\qquad \delta_BZ_u=0.
\tag{8}
$$

It belongs to the complete degree-$n+2$ first Koszul cycle space of I. Its normalization and higher-cycle repairs are part of the problem. In particular, the separate [tail-syzygy connecting calculation](tail-syzygy-connecting-map.md) constructs a canonical balanced lift with zero bare connecting class. That class cannot silently be identified with the specified source-tail lift used for universal detection.

## A uniform mandatory pole

One tempting comparison uses

$$
u_*=a_0^{n-2}a_n,\qquad
h_*=a_0u_*=a_0^{n-1}a_n,\qquad
h_2=a_1u_*.
$$

Then

$$
\frac{\mathsf S_{u_*}(f)}{B_0}
=\Theta_{h_2}(Q)-\frac{B_1}{2B_0}\Theta_{h_*}(Q).
\tag{9}
$$

The expression in (9) is not polynomial on every genuine highest source. The following calculation fixes the normalization correction that any unconditional comparison with a polynomial source defect must retain.

Take the symbolic family, for every $n\ge2$,

$$
Q=n g_0^{n-2}g_1^2-2(n+1)g_0^{n-1}g_2.
\tag{10}
$$

This is a genuine source of coefficient degree n, and $\mathsf L_gQ=0$ by direct differentiation. Its coefficients needed here are

$$
f=n a_0^{n-2}a_1^2-2(n+1)a_0^{n-1}a_2,
$$

$$
c_1=-\frac{a_0^{n-1}a_1}{n},\qquad
c_2=\frac{a_0^n}{2n-1},\qquad c_r=0\ (r>2).
\tag{11}
$$

In particular, this family satisfies the full highest-source criterion; it is not merely an ambient nilpotent vector.

Use the formal square-root coefficients

$$
q_j(B)=[z^j]\left(1+\sum_{r=1}^{2n}\frac{B_r}{B_0}z^r\right)^{1/2},
$$

and define the actual polynomials

$$
F_n=B_0^nq_n,\qquad R_N=B_0^Nq_N.
\tag{12}
$$

They satisfy

$$
F_n=\alpha_n^{-1}(a_0^{2n-1}a_n),\qquad R_N\in I_N.
$$

The first equality is substitution into the formal square root. The second uses that the square root of a square of a degree-n form has no coefficient of index $N=n+1$.

There is a second exact inverse:

$$
\boxed{
G_n:=\frac{B_1F_n/2+\dfrac{n+1}{2n-1}R_N}{B_0}
=\alpha_n^{-1}(a_0^{2n-2}a_1a_n).}
\tag{13}
$$

To verify polynomiality, set $c_n=\binom{1/2}{n}$. The constant-in-$B_0$ terms in the numerator cancel because

$$
\binom{1/2}{n+1}=-\frac{2n-1}{2(n+1)}c_n.
$$

Pullback of the quotient in (13) gives the claimed coefficient monomial, so the degree-n isomorphism proves the equality.

The first two $B_0$ layers give

$$
F_n\big|_{B_0=0}=c_nB_1^n,
$$

$$
G_n\big|_{B_0=0}
=\frac{2n(n-2)c_n}{(2n-3)(2n-1)}B_1^{n-1}B_2.
\tag{14}
$$

For completeness, the coefficient of $B_0$ in $F_n$ is
$(n-1)\binom{1/2}{n-1}B_1^{n-2}B_2$, and that in $R_N$ is
$n c_nB_1^{n-1}B_2$. Inserting them into (13) proves (14). The formula includes its empty-factor endpoint at $n=2$ without a separate rank calculation.

The $r=0$ contribution to $\Theta_{h_*}$ has an explicit factor $B_0$. Using (11)--(14), its complete boundary value is therefore

$$
\begin{aligned}
\left.\Theta_{h_*}(Q)\right|_{B_0=0}
&=-\frac{B_1}{n}\left.G_n\right|_{B_0=0}
+\frac{B_2}{2n-1}\left.F_n\right|_{B_0=0}\\
&=\boxed{\frac{\binom{1/2}{n}}{(2n-3)(2n-1)}B_1^nB_2\ne0.}
\end{aligned}
\tag{15}
$$

Consequently (9) has the genuine simple pole

$$
\boxed{-\frac{\binom{1/2}{n}}{2(2n-3)(2n-1)}
\frac{B_1^{n+1}B_2}{B_0}.}
\tag{16}
$$

Thus (9) cannot equal a scalar multiple of a polynomial source-tail defect on all genuine highest sources without additional correction. This is a uniform operator comparison, not a finite instance or a substitute source family for the original kernel problem.

The scope is limited. The source (10) is not asserted to satisfy the moment row or all-lift kernel condition. Under all $\Theta_h=0$, both terms on the right of (9), and hence this pole, vanish. Equations (15)--(16) therefore do not refute the desired all-lift implication; they prevent an unconditional comparison from silently omitting its normalization correction.

## Remaining comparison

The scalar family (3) is faithful on every f. The actual all-lift premise yields only the contracted linear-syzygy family (5), with its complete multiplier dependence. Its bare connector is distinct from the specified source-tail class. The universal tail detector still needs an exact comparison retaining that chosen lift, the pole correction, and the ordinary higher-cycle repairs.

No implication from $\mathsf S_u(f)=0$ for every u to $\mathsf C(uf)=0$ for every u has been proved. No universal equality between (9) and the source-tail defect is asserted. Detection of every nonzero genuine highest source, the source-defect bridge, rectangle injection, and RC remain unresolved.
