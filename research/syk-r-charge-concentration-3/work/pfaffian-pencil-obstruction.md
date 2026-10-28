# Obstruction to a two-form coefficient pencil

Date: 2026-10-28. Status: the uniform actual-family obstruction below has a complete algebraic proof; independent review remains pending. It includes arbitrary off-diagonal body two-forms and retains every Pfaffian normal. It does not exclude unrestricted independent entries of the two-form matrix or refute RC.

The unit [entry](../ENTRY.md) was reread in full for this continuation. No finite parameter enumeration or numerical exterior rank computation is used. The proof uses the accepted exact [Gaussian compound normal form](pfaffian-third-residual.md), without rechecking that result.

## Actual pencil family

Let $q=2h+1\ge3$, $\dim U=q$, and $\dim W=2q+3$. Choose arbitrary scalar alternating forms $A_0,A_1\in\Lambda^2U^*$ and arbitrary actual two-forms $\beta_0,\beta_1\in\Lambda^2W$. Put

$$
\Omega=\beta_0\iota_{A_0}+\beta_1\iota_{A_1},
\qquad
\Psi=\exp(\Omega)\omega_U,
\qquad
C=\eta+\Psi,
\tag{1}
$$

where $\eta\in\Lambda^qW$ is arbitrary. Thus the entries of the full skew two-form matrix span at most a two-dimensional body coefficient space. No simultaneous Darboux decomposition, constant-rank pencil hypothesis, or common radical is imposed.

**Theorem.** For every odd $q\ge7$, every coefficient (1) has

$$
\boxed{
h_C^{q+1}\ge
\frac{1}{h+1}\binom{2q+3}{q}
-(h+1)\left[\binom{2q+3}{3}+1\right]>0.}
\tag{2}
$$

Consequently this entire two-form pencil family fails first-wall exactness, even with arbitrary full $\eta$ and every higher Pfaffian component retained.

## A common isotropic plane

Any two alternating forms on a $(2h+1)$-dimensional vector space have a common isotropic $(h+1)$-plane B. Here is an elementary induction which does not classify pencils.

For $h=0$ the assertion is immediate. For $h\ge1$, choose $0\ne v\in\ker A_0$, which exists in odd dimension. Choose a hyperplane $L\subseteq U$ containing v and contained in $\ker A_1(v,-)$. If the latter functional is nonzero, its kernel is the required hyperplane; otherwise any hyperplane containing v works. Both restricted forms descend to $L/\mathbb Cv$, of dimension $2h-1$. By induction they have a common isotropic h-plane there. Its inverse image is a common isotropic $(h+1)$-plane B in U.

In particular,

$$
A_i(B)\subseteq\operatorname{ann}(B)\subset U^*,
\qquad\dim\operatorname{ann}(B)=h,
\qquad i=0,1.
\tag{3}
$$

The plane may depend on the scalar pencil; the dimension argument below is pointwise and does not require choosing it algebraically over the parameter space.

## The entire Pfaffian form on U-degree one

The Gaussian normal form has only its first compound on U-degree one. Therefore, for every $\alpha\in U\otimes\Lambda^qW$,

$$
\boxed{
\Psi\wedge\alpha=0
\quad\Longleftrightarrow\quad
(A_0\otimes\beta_0+A_1\otimes\beta_1)\alpha=0.}
\tag{4}
$$

The right side is a map to $U^*\otimes\Lambda^{q+2}W$, with the fixed determinant twist suppressed. To see why all higher components are retained in (4), $e^\Omega\alpha=\alpha$ because $\Omega$ contracts two U factors. In $e^{-\Omega}\varepsilon_\Psi e^\Omega\alpha$, only one cross contraction can survive. Its value is exactly the Hodge transform of the right side of (4). The conjugating exponential is polynomial and invertible after the actual even-form substitution. Thus (4) is not a truncation to the first Pfaffian component.

Restrict (4) to $B\otimes\Lambda^qW$. By (3), its target lies in

$$
\operatorname{ann}(B)\otimes\Lambda^{q+2}W.
$$

Writing $n=2q+3$, the kernel consequently has dimension at least

$$
\begin{aligned}
(h+1)\binom nq-h\binom n{q+2}
&=\left[(h+1)-\frac{h(h+2)}{h+1}\right]\binom nq\\
&=\frac{1}{h+1}\binom nq.
\end{aligned}
\tag{5}
$$

Here $\binom n{q+2}=\binom n{q+1}=\frac{h+2}{h+1}\binom nq$. Equation (5) is an exact dimension imbalance of the actual rectangular block.

## The cycle condition and incoming image

On the kernel in (5), the remaining cycle equation is $\eta\alpha=0$. Its target is contained in $B\otimes\Lambda^{2q}W$, of dimension $(h+1)\binom n3$. Hence the actual degree-$(q+1)$ cycle space in $B\otimes\Lambda^qW$ has dimension at least

$$
\frac{1}{h+1}\binom nq-(h+1)\binom n3.
\tag{6}
$$

The incoming quotient is essential. If $Cv$ lies in $B\otimes\Lambda^qW$, its U-degree-q component forces $v_W=0$, because it is exactly $\omega_Uv_W$. All U degrees of $\Psi v_U$ are even, whereas $\eta v_U$ has U degree one. If $\eta\ne0$, the U-degree-one condition then forces $v_U\in B$. Thus the incoming intersection has dimension at most $h+1$. If $\eta=0$, that intersection is zero, since $\Psi v_U$ has no U-degree-one component. Subtracting the common upper bound $h+1$ from (6) proves the first inequality in (2).

## Uniform positivity

For $q\ge7$, binomial monotonicity gives

$$
\frac{\binom nq}{(h+1)^2\binom n3}
\ge
\frac{4q(q-1)(2q-1)(2q-3)}{210(q+1)^2}.
\tag{7}
$$

The right side increases with q: write its first two factors as $q/(q+1)$ and $(q-1)/(q+1)$, both increasing, while the remaining positive factors increase as well. Its value at the endpoint $q=7$ is $1001/560>3/2$. Consequently the expression in (2) is at least

$$
(h+1)\left[\frac12\binom n3-1\right]>0.
$$

This proves (2) uniformly; no exterior instance was assembled.

## Scope

The obstruction applies to every body two-form pencil, including pencils with moving radical and pencils that cannot share a Darboux decomposition on the odd-dimensional W. It is stronger in this direction than the separate [Boolean specialization obstruction](pfaffian-boolean-obstruction.md).

It also explains why changing a factorable matrix to a two-form pencil cannot supply the desired witness. Any successful Pfaffian specialization for $q\ge7$ must have body coefficient span at least three. That necessary condition is not a sufficient rank theorem. The independent-entry compound Tor problem, the corrected higher transfer operations, and generic RC remain unresolved.
