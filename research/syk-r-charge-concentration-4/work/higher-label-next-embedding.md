# The complete next-kernel inclusion at every positive label

Date: 2026-11-15. Status: the full differential parameterization, exact Cartan annihilation, injectivity, and exhaustion below have uniform derivations, pending independent review. They close the higher-label inclusion gap left after the spherical-pairing theorem. The one-site contraction scalars, crossed radical, and ordinary-compound rank are separate targets.

The [entry](../ENTRY.md) was reread in full. The actual body presentation is the [complete Howe module](../../syk-r-charge-concentration-3/work/spin-body-decomposition.md), its Frobenius map is fixed by [the full matrix potential](body-spherical-pairing.md), and the next-kernel character is the one in [the positive-depth normal](positive-depth-ward-normal.md). The companion [null-Cartan derivation](higher-label-null-cartan.md) records the exact affine identity and full relation placement. No finite physical-parameter enumeration or numerical rank certificate is used.

## The actual full inclusion

Fix

$$
s\ge0,\qquad c\ge1,\qquad
h\ge\max\{2,s+2c-1\},\qquad m=s+c.
$$

Let $S=\mathbb C[x_1,x_2,x_3]$, $Q=x_1^2+x_2^2+x_3^2$, and identify generator spin $c$ with the symmetric trace-free rank-$c$ tensors on $\mathbb C^3$. Let $U=R_h$ and let $P_h=(P_b)$ be the fixed harmonic Pfaffian vector of the actual matched spin net:

$$
\Omega_h(x)P_h(x)=0,
\qquad
\operatorname{span}\{P_b\}=\mathcal H_h,
\qquad
(P_b)=\operatorname{Ann}(Q^{h-1}).
\tag{1}
$$

The parameter space is

$$
\boxed{\mathcal P_{h,s}
=S_{h+s}/Q^{s+1}S_{h-s-2}.}
\tag{2}
$$

A negative polynomial degree means zero. For a representative $R$, define

$$
\boxed{
F_R=Q^{m+1}\operatorname{STF}\!\left[
\partial^{\otimes c}(Q^{-s-1}R)\right],
\qquad
G_R=P_h(\partial)F_R.
}
\tag{3}
$$

The symmetric derivatives have no factorial divisor; contraction against $\xi^{\otimes c}$ is $D_\xi^c$ when $Q(\xi)=0$, where $D_\xi=\xi\cdot\partial$. Leibniz expansion cancels every denominator in (3). Thus $F_R$ is a literal generator-valued polynomial of degree $h+m$, and $G_R$ has degree $m$.

Let $M=M_{s,2c}$. Its complete actual middle Frobenius map is

$$
\Phi_{s,c}:M_m\xrightarrow{\sim}\mathcal W_{s,c}
\subset S_m\otimes R_c,
$$

where $\mathcal W_{s,c}$ is the Fischer annihilator of the entire middle relation space. Use the exact potential $Q^s\operatorname{Sym}^{2c}R(x)$ and the invariant generator form to fix this map, as in the spherical-pairing theorem.

**Inclusion theorem.** Formula (3) has values in $U\otimes\mathcal W_{s,c}$, depends only on the parameter class (2), and gives the actual isomorphism

$$
\boxed{
\mathcal P_{h,s}\xrightarrow{\sim}
N_{h,s,c}:=
\ker\left[
\Omega_+:U\otimes M_m\longrightarrow U^*\otimes M_{m+1}
\right],
\qquad
[R]\longmapsto Y_R=\Phi_{s,c}^{-1}G_R.
}
\tag{4}
$$

The inverse in (4) is the full finite catalecticant inverse on the actual quotient. The subsequent [constrained spherical inverse theorem](body-spherical-inverse.md) proves that it can be evaluated by pointwise inversion of the spherical weight after Fischer-to-sphere conversion, precisely on the complete relation annihilator. Pointwise invertibility alone would not justify that placement. Formula (4) fixes the embedding in the complete middle body; it does not choose an arbitrary copy of its representation character.

## The common harmonic differential kernel

We use the accepted apolar identity (1) in its degreewise form. For $k\ge0$,

$$
\boxed{
\ker\left[P_h(\partial):S_{h+k}\longrightarrow U\otimes S_k\right]
=Q^{k+1}S_{h-k-2}.
}
\tag{5}
$$

Indeed the left side is the degree-$h+k$ inverse system of the full ideal $\operatorname{Ann}(Q^{h-1})$. It consists of derivatives of order $h-k-2$ of $Q^{h-1}$; if that order is negative, it is zero. Harmonic decomposition of the differentiating polynomial shows that this derivative space is exactly the right side, with a nonzero scalar on every harmonic summand. This is the same common differential kernel used by the retained label-two parameterization, at its literal indicated degree.

For quotient descent, take $R=Q^{s+1}R_0$. Then (3) simplifies exactly to

$$
F_R=Q^{m+1}\operatorname{STF}(\partial^{\otimes c}R_0).
$$

When the derivative is nonzero, its polynomial degree is $h-m-2$. Equation (5), with $k=m$, therefore gives $G_R=0$. If $h-m-2<0$, the derivative itself is zero. This proves that (3) descends through (2), including every physical boundary.

The literal auxiliary equation is immediate from (1):

$$
\boxed{\Omega_h(\partial)G_R=0.}
\tag{6}
$$

The remaining body-annihilator condition is proved next; it is not replaced by (6).

## The full Cartan relation test

The complete body module has bottom generator $R_c$ and first relation the top Cartan factor

$$
R_{s+c+1}\subset S_{s+1}\otimes R_c.
$$

In Cartesian tensor coordinates its complete coherent orbit is spanned by

$$
(\xi\cdot x)^{s+1}\xi^{\otimes c},
\qquad Q(\xi)=0.
\tag{7}
$$

The tensor $\xi^{\otimes c}$ is trace free because $\xi$ is null. It is the same highest-flavor generator as in the original Cartan presentation, with the coefficient and generator factors transported by one diagonal rotation. The coherent orbit spans the whole irreducible relation factor.

At middle degree $m=s+c$, every relation is a linear combination of (7) multiplied by arbitrary $p\in S_{c-1}$. Under the full componentwise Fischer pairing, annihilation of all such products is equivalent to the literal polynomial conditions

$$
\boxed{
D_\xi^{s+1}\bigl(\xi^{\otimes c}:G\bigr)=0
\quad\text{for every null }\xi.
}
\tag{8}
$$

The output polynomial has degree $c-1$, and arbitrary tests $p$ detect every one of its coefficients. Thus (8) is the entire middle Cartan annihilator, not only a test on one relation or one body-spin component. Relation dependencies, if written redundantly, do not change this annihilator description.

## Exact affine-quadratic identity

For every null $\xi$, the restriction of $Q$ to a line in that direction is affine:

$$
Q(x+t\xi)=Q(x)+2t(\xi\cdot x).
$$

Consequently the following differential identity is exact:

$$
\boxed{
D_\xi^{s+1}\left[
Q^{s+c+1}D_\xi^c(Q^{-s-1}R)
\right]
=Q^cD_\xi^{s+c+1}R.
}
\tag{9}
$$

For completeness, let $a=s+1$, $b=c$, and first set an affine coordinate $q=t$. On a monomial $t^n$, the operator

$$
\partial_t^a t^{a+b}\partial_t^b t^{-a}
$$

has coefficient $n_{\underline a}(n-a)_{\underline b}=n_{\underline{a+b}}$, exactly that of $t^b\partial_t^{a+b}$. This proves the identity of differential operators with rational coefficients. An affine change of variable gives the same identity for $q=\alpha+\beta t$, with the factors of $\beta$ identical on both sides. The case $\beta=0$ is immediate. In (9) all compensated derivatives are polynomial, so the identity extends across $Q=0$ as well. No nonzero-direction or nonzero-denominator boundary is excluded.

Since contraction with a null tensor kills every trace correction,

$$
\xi^{\otimes c}:F_R
=Q^{m+1}D_\xi^c(Q^{-s-1}R).
$$

Commuting the constant-coefficient operator $P_h(\partial)$ through (9) therefore gives

$$
D_\xi^{s+1}(\xi^{\otimes c}:G_R)
=P_h(\partial)\left[Q^cD_\xi^{m+1}R\right].
\tag{10}
$$

The polynomial in brackets has degree $h+c-1$ and belongs exactly to

$$
Q^cS_{h-c-1}.
$$

Equation (5), now with $k=c-1$, kills it. Thus every condition (8) holds, proving

$$
\boxed{G_R\in U\otimes\mathcal W_{s,c}.}
\tag{11}
$$

This is the missing full-body condition: both the coefficient derivatives and the generator contraction occur before the apolar vanishing, at their actual degrees.

## Catalecticant placement and the actual next kernel

The perfect middle Frobenius pairing identifies $M_m$ with the Fischer annihilator $\mathcal W_{s,c}$ of its complete relation space. For a middle class $Y$ and any critical polynomial test $Z$, the actual Frobenius adjoint identity for multiplication by the body coefficient gives, up to the fixed auxiliary skew sign,

$$
\langle\Omega_+Y,Z\rangle_{m+1,m-1}
=\langle\Phi_{s,c}Y,\Omega_h(x)Z\rangle_F
=\langle\Omega_h(\partial)\Phi_{s,c}Y,Z\rangle_F.
\tag{12}
$$

Every critical polynomial is a valid test before quotienting; the relation subspace is automatically annihilated because multiplication preserves the body relations. Consequently

$$
\Omega_+Y=0
\quad\Longleftrightarrow\quad
\Omega_h(\partial)\Phi_{s,c}Y=0
$$

as a literal polynomial equation on the complete dual body. Equations (6) and (11) therefore put $\Phi_{s,c}^{-1}G_R$ in the actual next first-factor kernel. The matrix potential, full target quotient, and every incoming relation are retained in this passage.

## Nonzero map on every parameter spin

The harmonic decomposition of (2) is multiplicity free:

$$
\mathcal P_{h,s}
=\bigoplus_{a=0}^{s}Q^a\mathcal H_{h+s-2a}.
\tag{13}
$$

Fix one summand and put $j=h+s-2a$. Choose a nonzero null vector $\xi$ and the actual coherent parameter

$$
R=Q^a(\xi\cdot x)^j.
$$

The null directional derivative kills $\xi\cdot x$ itself and differentiates only the radial power. Hence

$$
\boxed{
\xi^{\otimes c}:F_R
=2^c(a-s-1)_{\underline c}
Q^a(\xi\cdot x)^{j+c}.
}
\tag{14}
$$

Every factor in $(a-s-1)_{\underline c}$ is a negative integer because $0\le a\le s$. The scalar is therefore nonzero. The null power $(\xi\cdot x)^{j+c}$ is harmonic and is not divisible by $Q$. Its total polynomial degree after the displayed radial factor is $h+m$.

If $G_R$ were zero, contraction against $\xi^{\otimes c}$ would show that every harmonic Pfaffian differential kills the nonzero polynomial in (14). By (5), it would then be divisible by $Q^{m+1}$. Its radial exponent is $a\le s<m+1$, so this is impossible. Thus (3) is nonzero on each summand in (13).

The construction is equivariant under the same diagonal flavor rotation: $Q$, the trace-free projection, the derivative tensor, and the harmonic Pfaffian vector are all covariant with their stated actions. Each irreducible summand in (13) therefore maps injectively, and their distinct total spins prevent cancellations between summands. This proves injectivity on the entire quotient, rather than only on coherent parameters.

## Exhaustion and scope

The parameter dimension is

$$
\dim\mathcal P_{h,s}
=\sum_{a=0}^{s}[2(h+s-2a)+1]
=(2h+1)(s+1).
$$

The accepted actual critical first-factor injection, next surjection, and complete body character give exactly the same dimension for $N_{h,s,c}$ in (4). Since the map is injective and already has values in that full kernel, it exhausts it. This proves the inclusion theorem.

Tensoring with

$$
V_{\operatorname{Sp}_{2h+2}}(2^{h+1-s-2c},1^{2c})
$$

restores the complete physical symplectic multiplicity. No multiplicity is pruned by the scalar parameterization.

For $c=1$, formula (3) is the retained label-two expression. For every $c\ge2$, it supplies a uniform actual dual inclusion and fixes the middle embedding through the full catalecticant, rather than extrapolating a scalar body model. The previously proposed exponent $-m$ is not used.

The theorem does not evaluate the higher-label one-site Gram or vector contractions. The subsequent [constrained inverse](body-spherical-inverse.md), [closed source spectrum](higher-label-source-spectrum.md), and [spherical recurrence](higher-label-spherical-source.md) give their complete finite contractions without a remaining quotient solve. Their signed cancellation, the crossed two-site image condition, actual antisymmetric lift, inter-spin normal blocks, eta action, and universal RC proposition remain separate obligations.
