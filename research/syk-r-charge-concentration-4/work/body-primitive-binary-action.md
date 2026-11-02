# The actual primitive quotient respects the binary action

Date: 2026-11-01. Status: the complete parity action and the canonical quotient identification below are proved. They strengthen the binary-module bridge but do not identify the full normalized multipliers or a repaired Schur operator with a smaller body module. Independent review is pending.

The [entry](../ENTRY.md) and the current continuation govern this exploration. The [binary Cartan presentation](body-binary-reduction.md) and [actual primitive quotient](body-primitive-quotient.md) are inputs. Every parameter remains symbolic; no finite physical rank calculation is used.

## The action on the full quotient generators

Let $M=M_{s,2c}$, $s\ge0$, $c\ge1$, $m=s+c$, and $R=M/yM$. Set $T=\mathbb C[x,z]$ and retain the actual operator

$$
\mathcal D=zE-xF.
$$

It commutes with $y$, and its commutator with a polynomial $f(x,z)$ is a multiple of $y$. Thus it is a degree-one $T$-linear operator on $R$ as well as on $\operatorname{Ann}_M(y)$.

On the original generator $v_j=u^{2c-j}v^j$, the exact action modulo $y$ is

$$
\mathcal Dv_j=jzv_{j-1}-(2c-j)xv_{j+1}.
\tag{1}
$$

Use precisely the invertible generator changes of the binary-presentation theorem:

$$
f_a^{\rm ev}=\frac{\binom{2c}{2a}}{\binom ca}v_{2a},
\qquad
f_a^{\rm odd}=\frac{\binom{2c}{2a+1}}{\binom{c-1}a}v_{2a+1}.
\tag{2}
$$

The even range is $0\le a\le c$ and the odd range is $0\le a\le c-1$. Substitution in (1) gives the two complete formulas

$$
\boxed{\mathcal Df_a^{\rm odd}
=2c\bigl(zf_a^{\rm ev}-xf_{a+1}^{\rm ev}\bigr),}
\tag{3}
$$

$$
\boxed{\mathcal Df_a^{\rm ev}
=\frac{a(2c-2a+1)}c\,z f_{a-1}^{\rm odd}
-\frac{(c-a)(2a+1)}c\,x f_a^{\rm odd}.}
\tag{4}
$$

The zero endpoint coefficients remove the nonexistent generator terms. For example, the coefficient in the first term of (4) is

$$
2a\frac{\binom{2c}{2a}}{\binom{2c}{2a-1}}
\frac{\binom{c-1}{a-1}}{\binom ca}
=\frac{a(2c-2a+1)}c.
$$

The other coefficients follow from the same adjacent-binomial identities. The formulas are on actual quotient modules, because (1) is induced by the original body operator; relation compatibility is not a new assumption.

## One parity direction is an exact binary intertwiner

Recall the proved models

$$
R^{\rm ev}\cong\mathcal C_{s,c},\qquad
R^{\rm odd}\cong\mathcal C_{s,c-1},
$$

with the hidden binary $\mathfrak{sl}_2$ acting in the standard way on both $(x,z)$ and $(U,V)$. Identify $f_a^{\rm ev}$ with $U^{c-a}V^a$ and $f_a^{\rm odd}$ with $U^{c-1-a}V^a$.

Equation (3) is exactly

$$
\boxed{\mathcal D:R^{\rm odd}\to R^{\rm ev}
\quad=\quad 2c(zU-xV)\cdot-.}
\tag{5}
$$

The bracket $zU-xV$ is invariant under the simultaneous binary $\mathfrak{sl}_2$. Therefore (5) intertwines that action, not merely its Cartan weights. It acts on the complete Cartan quotients and preserves their actual $x,z$ multiplication.

The reverse formula (4) generally does not intertwine the same binary action. For $s\ge1$ and $c\ge2$, its value on the highest generator is $-xU^{c-1}$. If that direction were equivariant, applying the standard lowering operator and dividing by $c$ would give coefficients $-1/c$ and $-(c-1)/c$ on $zU^{c-1}$ and $xU^{c-2}V$. Formula (4) at $a=1$ instead gives $(2c-1)/c$ and $-3(c-1)/c$. Since the first relation degree is $s+1\ge2$, these different degree-one polynomial values remain different in the target. At $s=0$, degree-one relations must instead be retained, so this particular nonintertwining conclusion is not transferred to that boundary. The endpoint $c=1$ is specified directly by (3)–(4), without importing a scalar-body theorem.

## The actual annihilator quotient is canonical

Let $N=\operatorname{Ann}_M(y)=N^P\oplus N^Q$ be the complete split annihilator module. Its perfect actual Frobenius duality with $R$ identifies the $P$ family with the dual of the even quotient, and the $Q$ family with the dual of the odd quotient, with the established degree shifts.

The original flavor operators are skew for the body Frobenius pairing, while multiplication by the even body forms is self-adjoint. Since $Ez=2y$ and $Fx=2y$,

$$
\mathcal D^{\mathsf T}=-Ez+Fx=-zE+xF=-\mathcal D.
\tag{6}
$$

Thus the actual map $\mathcal D:N^P\to N^Q$ is the negative transpose of (5). Transporting the binary actions by the same duality shows that it is binary-$\mathfrak{sl}_2$ equivariant.

After shifting the two bottom degrees to zero, the accepted identifications are

$$
N^P\cong\mathcal C_{c,s},\qquad
N^Q\cong\mathcal C_{c-1,s}.
$$

Their bottom generator spaces are both the irreducible $\operatorname{Sym}^s\mathbb C^2$. The proved middle primitive isomorphism makes the generator map nonzero. By equivariance it is one nonzero scalar times the identity in compatible binary highest-weight normalizations.

There is a canonical graded quotient

$$
\pi:\mathcal C_{c,s}\twoheadrightarrow\mathcal C_{c-1,s}
$$

induced by the identity on these generators. Indeed, the first module's highest relation $x^{c+1}U^s$ is $x$ times the target's highest relation $x^cU^s$, and their full binary orbits give the complete relation compatibility. Since each module is generated in degree zero, a $T$-linear map is determined by its generator map. Consequently

$$
\boxed{\mathcal D:N^P\to N^Q
\quad\text{is a nonzero scalar multiple of the canonical quotient }
\mathcal C_{c,s}\twoheadrightarrow\mathcal C_{c-1,s}.}
\tag{7}
$$

This improves the earlier statement that the quotient existed without identification of its hidden binary action. The scalar in (7) depends on the chosen compatible generator normalizations; no weight-dependent correction remains in this direction.

Equation (7) does not assert that the full three-variable body operators, their Lefschetz inverses, or the repaired higher Schur maps intertwine this quotient. The reverse action (4), the inherited pairings, and the actual embeddings into $M$ remain part of that separate transfer problem.
