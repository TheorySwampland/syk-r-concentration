# Full even primitive multiplication

Date: 2026-10-27. Author: Lacia.

Status: generic injection of the entire reduced primitive multiplication factor, with an explicit coefficient-codimension bound and an all-symplectic-form consequence. The argument is complete below and awaits independent review. It does not establish the raw degree-one kernel reduction or RC.

The [unit entry](../ENTRY.md) was reread in full. The Markdown style skill was applied. No finite exterior instance, enumeration, or numerical rank calculation is used. The scalar dimension comparison below is symbolic; its initial inequalities evaluate dimensions, not exterior matrices.

## Statement

Let

$$
s\ge1,\qquad q=2s+3,\qquad N=6s+6=2n,
\qquad E=\Lambda W,
$$

and fix a symplectic form $L$. Write $P_L^j$ for the primitive space in degree $j$. The actual factor from the [primitive multiplication construction](20261027-diagonal-singleton-primitive-injection.md#statement) is

$$
C_\alpha:S:=E^{2s}/\mathbb CL^s\longrightarrow T:=P_L^{2s+4},
\qquad
\alpha u\equiv L^{s-1}C_\alpha(u)\pmod{L^sE^{2s+2}}.
\tag{1}
$$

The target quotient is exactly $L^{s-1}P_L^{2s+4}$, so (1) is defined for every even coefficient $\alpha\in E^{2s+2}$.

Put

$$
A=\dim P_L^{2s+2},\qquad B=\dim S,\qquad T_s=\dim T,
\qquad \theta_s=B\left(\frac1A+\frac1{T_s}\right),
$$

$$
R_s=\operatorname{Cat}_{s+4}
=\frac1{s+5}\binom{2s+8}{s+4}.
\tag{2}
$$

**Theorem.** For every fixed $L$, generic primitive coefficients $\alpha\in P_L^{2s+2}$ make $C_\alpha$ injective on the entire source $S$. The bad coefficient locus, both in the primitive coefficient space and in the full space $E^{2s+2}$, has codimension at least

$$
\boxed{(1-\theta_s)R_s+1>rac7{12}\operatorname{Cat}_{s+4}+1.}
\tag{3}
$$

Moreover, for every $s\ge3$, or odd $q\ge9$, one nonempty open of full even coefficients makes $C_\alpha$ injective **for every symplectic form $L$ simultaneously**.

This controls the paired source as well as all positive-singleton sectors. Its coefficient family is the full primitive representation, rather than the constrained diagonal space. The separate compact Hodge-family construction addresses additional same-family requirements for forced kernels.

## Every source summand couples

Lefschetz decomposition gives

$$
S=\bigoplus_{j=1}^sL^{s-j}P_L^{2j},
\tag{4}
$$

a multiplicity-free sum of symplectic irreducibles. Fix its $j$th highest source

$$
u_j=L^{s-j}e_I,\qquad I=\{1,\ldots,2j\}.
$$

Choose $J\subset I$ of size $j-1$, and let $Z$ be the symplectic complement of these $2j$ pair planes. Then

$$
\operatorname{rank}_{\mathrm{Sp}}Z=3s+3-2j,
\qquad k=2s+3-j\le\operatorname{rank}_{\mathrm{Sp}}Z.
$$

The actual coefficient subspace

$$
f_JP_Z^k\subset P_L^{2s+2}
\tag{5}
$$

is irreducible under $\operatorname{Sp}(Z)$. Its product with $u_j$ in (1) is nonzero. Indeed, choose an isotropic monomial $e_K$ of degree $k$ in $Z$ and set $\alpha=f_Je_K$. The form

$$
\gamma=e_{I\setminus J}e_K
$$

is primitive of degree $2s+4$. There are $s-1$ pair planes complementary to its support. The product $u_j\alpha$ uses all $j-1$ pairs in $J$, and its remaining $L^{s-j}$ supplies exactly the other complementary pairs. Consequently

$$
u_j\alpha=c_j L^{s-1}\gamma\ne0,
\qquad c_j\ne0.
\tag{6}
$$

In particular, the quotient projection does not remove this product. Equivariance and irreducibility make the coefficient restriction (5) injective.

Set $d=s-j$. The rank and primitive degree in (5) are $s+3+2d$ and $s+3+d$. A symplectic subspace of rank $s+3$, together with $d$ isotropic vectors in its complement, embeds

$$
P^{s+3}(\mathbb C^{2s+6})
\hookrightarrow P_Z^{s+3+d}.
$$

Its dimension is $\operatorname{Cat}_{s+4}$. Thus the coefficient-slice rank at every highest source is at least $R_s$.

Every nonzero source in (4) degenerates to one of these highest lines: translate generically by the symplectic group and use a strictly dominant cocharacter on its largest nonzero primitive degree. The larger fundamental weight dominates the lower source summands. Equivariance and upper semicontinuity of rank therefore give

$$
\boxed{\operatorname{rank}(P_L^{2s+2}\xrightarrow{\,u\,}T)\ge R_s
\qquad(0\ne u\in S).}
\tag{7}
$$

## Actual rank stratum

The coefficient and target slots of the tensor $P_L^{2s+2}\otimes S\to T$ are irreducible. Every source summand couples by (6). The invariant Hermitian balancing argument from [almost Lefschetz injection](secondary-almost-lefschetz-injection.md#balanced-rank-stratum-estimate) therefore applies without a change of tensor: rescale the source-summand metrics so that its three normalized marginals are $I/A$, $I/B$, and $I/T_s$.

For a smooth affine source stratum on which the coefficient-to-target map has rank $\rho$, differentiating its kernels makes the tensor vanish on the tangent space times its two kernel slots. The three orthogonal projections then give

$$
\dim Y\le\theta_s\rho.
\tag{8}
$$

For a fixed projective source, vanishing of (1) imposes $\rho$ actual linear coefficient conditions. Its projective stratum has dimension at most $\theta_s\rho-1$. Equations (7)–(8) therefore make the bad coefficient incidence have codimension at least $(1-\theta_s)R_s+1$. Source projectivization is proper, so this is a closed bad locus.

The full coefficient map contains the primitive coefficient slice. A full-rank-$\rho$ source stratum is contained in the union of primitive-rank strata of rank at most $\rho$, so its dimension is still at most $\theta_s\rho$. The same argument proves the full-space codimension bound. It does not infer that codimension is preserved merely by inclusion of coefficient spaces.

## Uniform dimension margin

Put $B_0=\binom N{2s}$, so $B=B_0-1$. Adjacent-binomial ratios give

$$
\theta_s<\theta_s^0
:=(s+1)^2\frac{(2s+1)(5s+4)}{s(s+2)(4s+5)(6s+7)}.
\tag{9}
$$

For clarity, this follows by substituting

$$
\frac{\binom N{2s+2}}{B_0}
=\frac{(4s+6)(4s+5)}{(2s+1)(2s+2)},
\qquad
\frac{\binom N{2s+4}}{\binom N{2s+2}}
=\frac{(4s+4)(4s+3)}{(2s+3)(2s+4)}
$$

into $B_0/A+B_0/T_s$. The exact difference is

$$
\frac5{12}-\theta_s^0
=\frac{134s^3+275s^2+98s-48}
{12s(s+2)(4s+5)(6s+7)}>0
\qquad(s\ge1).
\tag{10}
$$

Thus $\theta_s<5/12<1$, proving generic injection and the second inequality in (3).

## Every symplectic form

Scaling $L$ changes neither the quotient in (1) nor its kernel. The symplectic parameter space therefore has projective dimension $\binom N2-1$. For $s\ge4$,

$$
\frac7{12}\operatorname{Cat}_{s+4}>\binom{6s+6}{2}.
\tag{11}
$$

At $s=4$, the scalar comparison is $7\cdot1430>12\cdot435$. The Catalan successive ratio is $2(2s+9)/(s+6)>3$, whereas the successive ratio of the binomial on the right is below three; their cross-multiplied difference is $72s^2+60s-42>0$. This proves (11) uniformly.

At $s=3$, the sharper formula (9) gives

$$
\theta_3^0=\frac{2128}{6375},\qquad
\left(1-\frac{2128}{6375}\right)\operatorname{Cat}_7>\binom{24}{2}.
\tag{12}
$$

The fixed-form coefficient codimension is uniform because all symplectic forms are linearly equivalent. Equations (3), (11), and (12) absorb the entire moving projective-form parameter cost. The closure of the union of bad full coefficients therefore has dimension strictly smaller than $E^{2s+2}$. Its complement proves the simultaneous assertion for $s\ge3$.

## Scope

The earlier [corank-two row theorem](corank-two-row-injectivity.md#irreducible-coupling-and-rank) already contains this even factor as the first coefficient slot of its stronger coupled tensor. Its multiple complementary slices also give a larger rank floor when $s\ge2$. Thus the present argument is an independent, simpler proof and quantitative formulation of an existing unrestricted primitive-factor injection, not a new obstruction removed from the critical problem. The compact Hodge coefficient restriction in the [forced-branch theorem](20261027-hodge-coefficient-forced-injection.md) is the additional same-family input used in this batch.

The theorem proves one-coefficient injection of the entire reduced even primitive factor, and its quantitative estimate controls moving symplectic forms. It supplies no claim that this full-space open meets a prescribed diagonal family; indeed the [binary-pencil obstruction](20261027-binary-lefschetz-pencil-kernel.md) still excludes every binary coefficient $F(L,A)$ of this degree.

For a fixed $L$, the primitive coefficient space is preserved by compact conjugation, and its fixed real form is Zariski dense. Thus the injection open has compact-real witnesses. Additional orbit-annihilator or polynomial-kernel equations must still be imposed on that same family. In particular, a rank-open statement for the fixed primitive factor does not automatically promote a leading-term reduction proved only on diagonal coefficients. The raw linear-kernel and full RC targets remain separate.
