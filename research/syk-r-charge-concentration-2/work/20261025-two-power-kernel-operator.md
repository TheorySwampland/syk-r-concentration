# Explicit operator for the two-power kernel

Date: 2026-10-25. Author: Lacia research team.

Status: the operator formula, its injectivity after the scalar quotient, and its companion identity are proved uniformly below, using the exact dimension theorem from the [two-power kernel note](20261025-two-power-primitive-kernel.md). They give an explicit parametrization of that entire special-family kernel. No injectivity assertion for the remaining actual $\beta$ operator is made.

The [unit entry](../ENTRY.md) was read in full. No finite exterior instance, enumeration, or numerical rank computation is used.

## Statement

Let $s\ge1$, let $\dim W=6s+6=2n$, and write $E^r=\Lambda^rW$. Choose a Darboux basis and set

$$
z_i=e_i\wedge f_i,\qquad
L=\sum_{i=1}^n z_i,\qquad
A=\sum_{i=1}^n\lambda_i z_i,
\qquad A^{[2]}=\sum_{i=1}^n\lambda_i^2z_i,
\tag{1}
$$

where the $\lambda_i$ are pairwise distinct and nonzero. In particular, $A^{[2]}$ is a two-form; it is different from the four-form $A^2=A\wedge A$. Multiplication by an even exterior form is denoted by that same symbol.

Let $\Lambda_L$ be contraction by the inverse symplectic form, normalized by $\Lambda_Lz_i=1$, and put

$$
H_A=[\Lambda_L,A].
$$

Define the degree-two operator

$$
\boxed{
R_s=A^{[2]}-\frac{A H_A}{s+2}
-\frac{A^2\Lambda_L}{(s+2)(s+3)}
:E^{2s-2}\longrightarrow E^{2s}.
}
\tag{2}
$$

Let

$$
\mathcal K_0=
\frac{\{u\in E^{2s}: A^{s+1}u\in L^sE^{2s+2}\}}
{\mathbb C L^s}.
\tag{3}
$$

This is the kernel of the actual primitive multiplication map $C_{A^{s+1}}$ in the [primitive moment-map note](20261025-fixed-column-primitive-moment-map.md). The operator (2), followed by the scalar quotient, gives an isomorphism

$$
\boxed{
\overline R_s:E^{2s-2}\xrightarrow{\;\sim\;}\mathcal K_0.
}
\tag{4}
$$

It is equivariant for $\prod_{i=1}^n\operatorname{SL}(\langle e_i,f_i\rangle)$.

There is also an explicit companion. The Lefschetz map

$$
L^{s+1}:E^{2s+2}\xrightarrow{\;\sim\;}E^{4s+4}
$$

is an isomorphism. Using its inverse only between these two indicated degrees, define

$$
\boxed{
B_s=-\frac{L\Lambda_L+(s+1)\operatorname{id}}{(s+2)(s+3)}
\,(L^{s+1})^{-1}A^{s+3}
:E^{2s-2}\longrightarrow E^{2s+2}.
}
\tag{5}
$$

Then

$$
\boxed{A^{s+1}R_sw=L^sB_sw\qquad(w\in E^{2s-2}).}
\tag{6}
$$

Thus every representative of the unreduced kernel has a unique expression

$$
u=R_sw+cL^s,\qquad
b=B_sw+cA^{s+1},\qquad
A^{s+1}u=L^sb,
\tag{7}
$$

with $w\in E^{2s-2}$ and $c\in\mathbb C$. The companion $b$ is unique because $L^s:E^{2s+2}\to E^{4s+2}$ is injective.

## Commutator identity

On the factor $\Lambda^\bullet\langle e_i,f_i\rangle$, let $N_i$ denote total exterior degree. The standard symplectic relations give

$$
H_A=\sum_i\lambda_i(1-N_i),\qquad
[H_A,A]=-2A^{[2]}.
\tag{8}
$$

The two multiplication operators $A$ and $A^{[2]}$ commute. Summing $[\Lambda_L,A^r]$ by the product rule for commutators and moving $H_A$ to the right therefore gives

$$
\Lambda_LA^r
=A^r\Lambda_L+rA^{r-1}H_A-r(r-1)A^{r-2}A^{[2]}.
\tag{9}
$$

Setting $r=s+3$ proves the exact operator identity

$$
\boxed{
A^{s+1}R_s
=-\frac{\Lambda_LA^{s+3}}{(s+2)(s+3)}.
}
\tag{10}
$$

This identity does not require an independent choice of a companion or any coefficient specialization beyond (1).

## Companion and injectivity

The ordinary symplectic Lefschetz relation is

$$
[\Lambda_L,L]|_{E^r}=(n-r)\operatorname{id}.
$$

For $v\in E^{2s+2}$ it gives

$$
\Lambda_LL^{s+1}v
=L^{s+1}\Lambda_Lv+(s+1)L^sv
=L^s\bigl(L\Lambda_L+(s+1)\operatorname{id}\bigr)v.
\tag{11}
$$

Here $n=3s+3$, so $L^{s+1}:E^{2s+2}\to E^{4s+4}$ is the central Lefschetz isomorphism. Substituting $v=(L^{s+1})^{-1}A^{s+3}w$ into (11), and then using (10), proves (5) and (6). In particular, $R_s$ lands in the numerator of (3).

The map $A^{s+3}:E^{2s-2}\to E^{4s+4}$ is injective by Lefschetz for the nondegenerate form $A$: its source degree plus the power is $3s+1\le n$. Contraction $\Lambda_L$ is injective in degree $4s+4>n$. Thus their composition is injective. Identity (10) implies that $R_s$ itself is injective.

These facts follow directly from the finite-dimensional $\mathfrak{sl}_2$ decomposition: on each primitive string, multiplication raises through its nonzero powers, and contraction lowers injectively above the middle degree. They hold for every allowed $s$ and every nonzero weight configuration.

## Scalar separation

The last issue is whether the scalar quotient could identify a nonzero $R_sw$ with $L^s$. Formula (2) gives

$$
\operatorname{im}R_s\subset
A E^{2s-2}+A^{[2]}E^{2s-2}.
\tag{12}
$$

We construct a functional on $E^{2s}$ that annihilates the right side of (12) but is nonzero on $L^s$.

The all-paired sector is the degree-$s$ piece of the Boolean algebra

$$
T_n=\mathbb C[z_1,\ldots,z_n]/(z_i^2).
$$

Choose $s$ disjoint triples $I_1,\ldots,I_s$ of pair indices; this uses only $3s$ of the $n=3s+3$ indices. For each triple $I_a$, set

$$
c_{a,i}=\prod_{r\in I_a\setminus\{i\}}
\frac{-\lambda_r}{\lambda_i-\lambda_r}
\qquad(i\in I_a).
$$

Lagrange interpolation at zero for polynomials of degree at most two gives

$$
\sum_{i\in I_a}c_{a,i}=1,\qquad
\sum_{i\in I_a}c_{a,i}\lambda_i=0,\qquad
\sum_{i\in I_a}c_{a,i}\lambda_i^2=0.
\tag{13}
$$

For a multilinear representative $F\in(T_n)_s$, define

$$
\ell(F)=
\left.
\prod_{a=1}^s\left(\sum_{i\in I_a}c_{a,i}\partial_{z_i}\right)F
\right|_{z=0}.
\tag{14}
$$

Extend $\ell$ by zero on all other singleton sectors of $E^{2s}$. Disjointness of the triples and (13) imply

$$
\ell(Au)=\ell(A^{[2]}u)=0\quad(u\in E^{2s-2}),
\qquad \ell(L^s)=s!\ne0.
\tag{15}
$$

To see the first assertion directly in the all-paired sector, the derivative that hits the linear factor $A$ or $A^{[2]}$ belongs to a single triple. The remaining derivatives avoid that triple, so the coefficient is respectively the second or third sum in (13). Terms removed by the relations $z_i^2=0$ cannot contribute to (14), whose derivative monomials are squarefree. Multiplication by $A$ and $A^{[2]}$ preserves every singleton pattern, so the extension to the other sectors also vanishes.

Equations (12) and (15) prove

$$
\operatorname{im}R_s\cap\mathbb CL^s=0.
\tag{16}
$$

Hence $\overline R_s$ is injective. The [exact kernel dimension theorem](20261025-two-power-primitive-kernel.md) gives

$$
\dim\mathcal K_0=\binom{6s+6}{2s-2}=\dim E^{2s-2},
$$

so this injection is the isomorphism (4), and (7) follows. Moreover, the coefficient of the scalar summand in (7) can be recovered by $c=\ell(u)/s!$.

## Equivariance and sector form

Every $z_i$ and its dual contraction are invariant under $\operatorname{SL}(\langle e_i,f_i\rangle)$. Consequently $L$, $A$, $A^{[2]}$, $\Lambda_L$, $H_A$, the indicated inverse Lefschetz map, and both operators (2) and (5) commute with the product of these groups. This proves the claimed equivariance.

Fix a singleton pattern containing $2a$ indices, and put $j=s-a$ and $m=n-2a=s+2j+3$. The source sector of $E^{2s-2}$ is $(T_m)_{j-1}$ tensored with its fixed singleton factor. On this factor, $\Lambda_L$ becomes $f_0=\sum_i\partial_i$, where $\partial_i$ is the Boolean lowering operator, and $H_A$ becomes $\sum_i\lambda_i(1-2z_i\partial_i)$. Thus (2) gives an explicit isomorphism

$$
(T_m)_{j-1}
\xrightarrow{\;\sim\;}
\ker\left[
A^{s+1}:(T_m/(L^s))_j\longrightarrow(T_m/(L^s))_{s+j+1}
\right]
\tag{17}
$$

for every $0\le a\le s$, with the zero source understood when $j=0$. Its dimension is $\binom m{j-1}$, exactly as in the fat-point calculation.

## Retained coefficient operator

Put $q=2s+3$, $D=L^s$, $\alpha=A^{s+1}$, and

$$
M=(L^s:E^{2s+3}\longrightarrow E^{4s+3})^{-1}.
$$

The [retained row operator](20261025-two-power-primitive-kernel.md#retained-row-equation) now has the explicit pullback

$$
\boxed{
\Phi_\beta(w)
=A^{s+1}M(\beta R_sw)-\beta B_sw
\in\operatorname{Ann}(L^s)^{4s+5},
\qquad w\in E^{2s-2}.
}
\tag{18}
$$

Its source is an ordinary exterior power, with no kernel condition left to solve. Its coefficient slot factors through

$$
\beta\in E^{2s+3}/(L^sE^3+A^{s+1}E^1).
\tag{19}
$$

Indeed, for $\beta=D\eta$ the middle inverse gives $M(\beta u)=\eta u$, and (6) makes (18) zero. For $\beta=\alpha x$ it gives $M(\beta u)=xb_u$, again making (18) zero. These are identities for the actual coefficient, not independent choices of the two terms in (18).

There is a corresponding exterior transpose. Set $C=(s+2)(s+3)$ and define

$$
N_s=(L\Lambda_L+s+1)(L^{s+1})^{-1}
:E^{4s+4}\longrightarrow E^{2s+2},
\qquad
J_s(v)=M(A^{s+1}v).
\tag{20}
$$

Equivalently, $L^sN_sh=\Lambda_Lh$; (11) proves existence and the injection of $L^s$ proves uniqueness. In this notation $B_s=-N_sA^{s+3}/C$.

Use exterior top pairing to define transposes. Multiplication by an even form and $\Lambda_L$ are self-transpose, while $H_A$ is skew-transpose. The latter follows from (8), because total degree in each pair is two in a nonzero top pairing. Consequently

$$
\boxed{
C R_s^{\vee}
=(s+1)(s+2)A^{[2]}+(s+1)A H_A-A^2\Lambda_L.
}
\tag{21}
$$

Here the commutators in (8)–(9) put the operators back in the displayed order. Also $N_s^{\vee}=N_s$ between the indicated complementary degrees. To check this, the transpose of (20) is

$$
(L^{s+1})^{-1}(\Lambda_LL+s+1).
$$

On $E^{4s+4}$, the relation $[\Lambda_L,L]=n-(4s+4)=-(s+1)$ makes the last factor $L\Lambda_L$. Applying (11) to $h=L^{s+1}v$ then gives exactly $N_sh$.

Define the explicit degree-$4s+8$ exterior form

$$
\boxed{
Q_\beta(v)
=R_s^{\vee}\bigl(\beta J_s(v)\bigr)
+\frac{A^{s+3}}{C}N_s(\beta v),
\qquad v\in E^{2s+1}.
}
\tag{22}
$$

Moving the operators across the top pairing in the retained tensor identity gives

$$
\operatorname{top}_W\bigl(\Phi_\beta(w)v\bigr)
=\operatorname{top}_W\bigl(wQ_\beta(v)\bigr).
\tag{23}
$$

Thus $Q_\beta$ is the transpose of (18). It vanishes on $L^sW$, and its coefficient dependence factors through (19). In particular, injectivity of (18) is equivalent to surjectivity of the fully explicit exterior map

$$
\boxed{
Q_\beta:E^{2s+1}/(L^sW)\longrightarrow E^{4s+8}.
}
\tag{24}
$$

All dependence on the two-power kernel has been removed from its source and target. Equations (20)–(22) retain contraction and inverse Lefschetz operators; they have not been reduced to multiplication by a single exterior form.

## Finite contraction formula

The inverse Lefschetz operators in (5) and (18)–(22) can themselves be written as finite polynomials in multiplication and contraction. For $a=s$ or $a=s+1$, let $p_a(X)$ be the interpolation polynomial specified by

$$
p_a\bigl(r(a+r+1)\bigr)
=\left(\frac{r!}{(a+r)!}\right)^2,
\qquad 0\le r\le s+1.
\tag{25}
$$

The interpolation nodes are distinct. On the central Lefschetz pair one has

$$
\boxed{
(L^a:E^{n-a}\longrightarrow E^{n+a})^{-1}
=p_a(L\Lambda_L)\Lambda_L^a.
}
\tag{26}
$$

For a primitive $p$ of degree $n-a-2r$, contraction of $L^{a+r}p$ exactly $a$ times produces

$$
\Lambda_L^aL^{a+r}p
=\left(\frac{(a+r)!}{r!}\right)^2L^rp,
\qquad
L\Lambda_LL^rp=r(a+r+1)L^rp.
$$

This proves (26) on every primitive string. The two parities of $n-a$ both have $0\le r\le s+1$, so the same interpolation range covers both required inverses.

Substitution in (18) or (22) gives a finite exterior differential operator with rational constants depending on $s$. Its coefficients are linear in the single coefficient $\beta$ and homogeneous of degree $s+3$ in the weights $\lambda_i$. No matrix inversion depending on $A$ or $\beta$ is required to define this tensor.

## Remaining condition

For positive distinct weights and balanced $\gamma=\beta+zA^{s+1}$, the [positive-power result](20261025-positive-power-moment-radical.md#full-constant-kernel) and the unique parametrization (7) identify the reduced constant kernel with

$$
\boxed{
\{w\in E^{2s-2}:\Phi_\beta(w)=0,
\quad \beta M(\beta R_sw)=0\}.
}
\tag{27}
$$

The scalar $c$ in (7) contributes zero to both conditions: its extra quadratic term is $c\beta^2=0$ because $\beta$ has odd degree. Proving surjectivity of (24) for one admissible coefficient would suffice to eliminate (27). This surjectivity, and existence of a suitable balanced coefficient within the constrained power family, remain unproved. The parametrization establishes neither generic constant-kernel vanishing nor RC by itself.

The subsequent [universal row-radical theorem](20261025-two-power-universal-row-radical.md) proves that the intersection of the kernels of (18) over all $\beta$ is zero. This class-dependent detection does not prove surjectivity of one map (24).
