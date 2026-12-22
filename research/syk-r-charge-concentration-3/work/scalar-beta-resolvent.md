# Exact scalar resolvent and a positivity obstruction

Date: 2026-10-28. Status: the operator identities and the uniform positivity obstruction below are proved by the displayed derivation. They retain every term of the actual operator. The scalar $\gamma_n$ remains unresolved. No finite parameter probe or numerical rank calculation is used.

Put

$$
c_r=\binom{2n}{r}^{-1},\qquad
E_r=e_r[2X],\qquad D_r=h_r^\perp,
\qquad T=T_n=\sum_{r=0}^{n}c_rM_{E_r}D_r.
$$

The [pinned accretivity theorem](https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09/problem/0039-syk-r-charge-concentration/attempt/20261027-primitive-detection/work/parity-sensitive-accretivity.md) makes $T$ invertible in every degree at most $n+1$. This established fact is reused. The target is

$$
\gamma_n=(T^{-1}e_{n+1})[1].
$$

The exact first-order comparison and the elementary filtration are recorded in [the preceding scalar note](stable-scalar.md). They are not reproved here.

## Elementary gauge and creation operator

Let

$$
\mathcal E(t)=\sum_{j\ge0}e_jt^j,
\qquad
A=\sum_{r=1}^{n}c_rM_{E_r}D_{r-1}.
$$

Since $\mathcal E(t)[X+x]=\mathcal E(t)[X](1+tx)$,

$$
D_r\bigl(\mathcal E(t)F\bigr)
=\mathcal E(t)(D_rF+tD_{r-1}F).
$$

Consequently the full actual operator satisfies

$$
\boxed{T M_{\mathcal E(t)}
=M_{\mathcal E(t)}(T+tA).}
\tag{1}
$$

Also $D_r(p_1F)=p_1D_rF+D_{r-1}F$, giving

$$
\boxed{A=[T,M_{p_1}].}
\tag{2}
$$

Define the degree-raising operator

$$
K=T^{-1}A,
\qquad g_0=1,\qquad g_{j+1}=Kg_j.
\tag{3}
$$

Only the inverse in degrees at most $n+1$ is required in what follows. Equations (1)-(3), as formal series truncated at $t^{n+2}$, give

$$
\boxed{
T^{-1}\mathcal E(t)
=\mathcal E(t)\sum_{j=0}^{n+1}(-t)^jg_j
\pmod{t^{n+2}}.
}
\tag{4}
$$

Indeed, applying $T$ to the right side gives $\mathcal E(t)(T+tA)\sum_j(-t)^jg_j=\mathcal E(t)$, because $Tg_0=1$ and $Tg_{j+1}=Ag_j$.

At the one-variable specialization $\mathcal E(t)[1]=1+t$. Hence (4) yields the exact nonalternating difference criterion

$$
\boxed{
\gamma_n=(-1)^n\bigl(g_n[1]-g_{n+1}[1]\bigr).
}
\tag{5}
$$

In particular, positivity and strict decrease of the specific scalar sequence $g_j[1]$ through $j=n+1$ would prove the conjectured sign. The next section shows why positivity of $K$ on the usual symmetric-function cones cannot supply that criterion.

## Uniform failure of positive-kernel interpretations

The first orbit vector is $g_1=p_1/(n+1)$. For every $n\ge2$, direct solution in degree two gives

$$
\boxed{
Kp_1=
\frac{(2n-1)p_1^2-p_2}{2n^2+n-2}
=\frac{2n h_1^2-2h_2}{2n^2+n-2}.
}
\tag{6}
$$

Thus $K$ does not preserve either the power-sum coefficient cone or the complete-homogeneous coefficient cone. More decisively, for every $n\ge3$,

$$
\boxed{
(Ke_2)[1]=[m_3](Ke_2)
=-\frac{2n-1}{(2n+3)(2n^2+n-2)}<0.
}
\tag{7}
$$

Since $e_2=m_{(1,1)}=s_{(1,1)}$, equation (7) excludes positivity of $K$ on the monomial and Schur coefficient cones as well. The coefficient of $m_3$ in a Schur expansion can come only from $s_3$, so the indicated Schur coefficient is also negative. The same value is the coefficient of $e_1^3$ in the elementary-product expansion. Thus the elementary cone also fails.

There is a pointwise consequence independent of basis conventions. The function $e_2$ is nonnegative on every finite alphabet of nonnegative real numbers, but $Ke_2$ is negative at the alphabet consisting of the single number $1$. Therefore $K$ cannot have a positive integral-kernel representation by evaluations on nonnegative real alphabets. A positive beta kernel of that type cannot establish (5). This statement concerns the full operator $K$; it does not rule out a smaller invariant cone containing only its orbit of $1$.

### Derivation of the negative coefficient

The calculation is symbolic in arbitrary $n\ge3$. Write

$$
a=1+\frac1n+2c_2,\qquad
u=\frac1n+c_2,\qquad
v=1+\frac3n+3c_2,\qquad
b=\frac1n+2c_2.
$$

In the basis $e_3,e_2e_1,e_1^3$, the exact images are

$$
\begin{aligned}
Te_3&=e_3+\frac1n e_2e_1,\\
T(e_2e_1)&=a e_2e_1+u e_1^3,\\
Te_1^3&=2c_3e_3+(6c_2+2c_3)e_2e_1+v e_1^3,\\
Ae_2&=b e_2e_1+c_2e_1^3.
\end{aligned}
\tag{8}
$$

These identities follow from $e_j[X+x]=e_j[X]+xe_{j-1}[X]$ and

$$
E_1=2e_1,\qquad E_2=e_1^2+2e_2,\qquad
E_3=2e_3+2e_2e_1.
$$

Put $Ke_2=xe_3+ze_2e_1+ye_1^3$. Solving $TKe_2=Ae_2$ first gives $x=-2c_3y$, and then

$$
y=\frac{a c_2-bu}{av-wu},
\qquad
w=6c_2+2c_3\left(1-\frac1n\right).
\tag{9}
$$

Using

$$
c_2=\frac1{n(2n-1)},\qquad
c_3=\frac3{2n(n-1)(2n-1)},
$$

the numerator and denominator reduce to

$$
a c_2-bu=-\frac{n+1}{n^2(2n-1)},
$$

$$
av-wu=
\frac{(n+1)(2n+3)(2n^2+n-2)}{n^2(2n-1)^2}.
$$

This proves (7). For completeness, the other two coefficients are

$$
x=\frac3{n(n-1)(2n+3)(2n^2+n-2)},
$$

$$
z=\frac1{2n}
+\frac{(2n+5)(2n-1)}{2(2n+3)(2n^2+n-2)}.
$$

The degree-two version of the same calculation gives (6). These are uniform operator identities; they do not sample physical values of $(q,N)$ or enumerate unknown ranks.

## Full vertex formula for the scalar resolvent

Let $B=T-I$. Define the linear functional $\mathscr L_n$ on polynomials in two auxiliary variables by

$$
\mathscr L_n(u^a v^b)=
\begin{cases}
c_a,&a=b\text{ and }1\le a\le n,\\
0,&\text{otherwise}.
\end{cases}
\tag{10}
$$

Introduce the formal vertex operator

$$
\mathcal V(u,v)F=
\mathcal E(u)^2F[X+v].
$$

Applying $\mathscr L_n$ coefficientwise gives exactly $B$. The elementary commutation factor is

$$
F[X+v]\text{ acting on }\mathcal E(u)^2
\quad\Longrightarrow\quad
\mathcal E(u)^2(1+uv)^2.
$$

More precisely, with the left-to-right operator order $\mathcal V(u_1,v_1)\cdots\mathcal V(u_k,v_k)$, moving all multiplication factors to the left yields one factor $(1+v_i u_j)^2$ for every $i<j$. Applying the remaining shifts to $\mathcal E(t)$ and then evaluating at the alphabet $1$ proves

$$
\boxed{
(B^ke_d)[1]
=[t^d]\,
\mathscr L_n^{\otimes k}
\left[
(1+t)
\prod_{i=1}^{k}(1+u_i)^2(1+t v_i)
\prod_{1\le i<j\le k}(1+v_i u_j)^2
\right].
}
\tag{11}
$$

This formula retains all actual coefficients $c_r$ and the original cutoff $r\le n$. Every polynomial coefficient on the right is nonnegative. It can be read as a weighted flow sum on an ordered directed acyclic graph: the internal edge $(i,j)$ has capacity two, the factor $1+t v_i$ has capacity one, the terminal factor $(1+u_i)^2$ has capacity two, and the functional imposes equal $u_i$ and $v_i$ exponents $1\le r_i\le n$ at every vertex. Its vertex weight is $c_{r_i}$. The explicit factor $1+t$ is retained.

For a scalar parameter $s$, the resolvent therefore has the exact local expansion

$$
\boxed{
\bigl((I+sB)^{-1}e_d\bigr)[1]
=\sum_{k\ge0}(-s)^k W_{n,k,d},
\qquad W_{n,k,d}\text{ given by (11)}.
}
\tag{12}
$$

The series converges for sufficiently small $|s|$. It determines the rational resolvent uniquely. On the actual degree $d=n+1$, the path from $s=0$ to $s=1$ has no pole: $I+sB=(1-s)I+sT$ remains strictly accretive for $0\le s\le1$. Hence (12) has an unambiguous analytic continuation to the target $s=1$.

Equation (11) is a positive formula for every coefficient $W_{n,k,d}$, but (12) still alternates with the number of internal vertices. Positivity of those coefficients and absence of poles do not exclude a zero of the analytically continued numerator. A successful resummation must account for the alternating vertex count; treating the flow sum as a positive representation of the inverse would be invalid.

## Continuation boundary

The new exact reductions are the orbit-difference formula (5) and the full vertex resolvent (11)-(12). The uniform negative coefficient (7) rules out positivity of $K$ on all of the usual elementary, monomial, Schur, complete-homogeneous and power-sum coefficient cones, as well as positive evaluation kernels on nonnegative alphabets. It does not refute positivity or decrease along the specific orbit $K^j1$.

The remaining possibilities are a smaller invariant orbit cone, a direct proof of $g_n[1]>g_{n+1}[1]$, or a sign-preserving resummation of the ordered flow formula. No nonvanishing theorem for the actual diagonal scalar, full rectangle injection, primitive determinant or RC follows from the present note.
