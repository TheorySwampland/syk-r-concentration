# A coupled Howe-net obstruction for the first Wick block

Date: 2026-10-27. Author: Lacia research team.

Status: a uniform lower bound for an entire actual three-body-form family, including arbitrary coupling to the two remaining body variables, awaiting independent review. The natural $\operatorname{Sp}(U)$-invariant three-form specialization has exponentially large first-block corank. Its formal Pfaffian net and exterior Tor therefore do not provide the required critical witness.

The [unit entry](../ENTRY.md) was reread in full for this batch. No finite exterior instance, enumeration, numerical rank certificate, or additional review of a completed result is used. The Markdown style skill was applied.

## Actual family

Let $q=2m+1$, and decompose the $2q$-dimensional body space as

$$
B=H\oplus Z,\qquad H=U\otimes F,
\qquad \dim U=2m,\quad \dim F=\dim Z=2.
$$

Give $U$ a symplectic structure, with Darboux basis $e_a,f_a$, $1\le a\le m$, and choose a basis $x,y$ of $F$. The three invariant quadratic forms on $H$ are

$$
\begin{aligned}
\Omega_{xx}&=\sum_a(e_a\otimes x)(f_a\otimes x),\\
\Omega_{xy}&=\sum_a\bigl((e_a\otimes x)(f_a\otimes y)
 +(e_a\otimes y)(f_a\otimes x)\bigr),\\
\Omega_{yy}&=\sum_a(e_a\otimes y)(f_a\otimes y).
\end{aligned}
\tag{1}
$$

Choose arbitrary actual two-forms $\omega_0,\omega_1,\omega_2\in\Lambda^2B$ satisfying only

$$
\omega_i\bmod Z\in
\langle\Omega_{xx},\Omega_{xy},\Omega_{yy}\rangle.
\tag{2}
$$

Their $H\wedge Z$ and $\Lambda^2Z$ coefficients are unrestricted. For arbitrary scalar skew matrices $h_0,h_1,h_2$ of odd size $q$, form

$$
\beta=h_0\omega_0+h_1\omega_1+h_2\omega_2.
\tag{3}
$$

The actual first Wick block is the square alternating map

$$
M_1(\beta):A\otimes\Lambda^{2m}B
\longrightarrow A^*\otimes\Lambda^{2m+2}B,
\qquad \dim A=q.
\tag{4}
$$

The formal matrices need not have a common invariant decomposition. In particular, they may be the constant-rank $\mathfrak{sl}_2$ net in the [three-form Tor note](20261027-critical-wick-three-form-tor.md#a-formal-net-for-every-odd-order).

## Uniform bound

**Theorem.** Every coefficient in (2)–(3) satisfies

$$
\boxed{\qquad
m\ge15
\quad\Longrightarrow\quad
\operatorname{corank}M_1(\beta)\ge2^{m-15}.
\qquad}
\tag{5}
$$

If the $H\wedge Z$ coefficients vanish, the stronger estimate is

$$
\boxed{\qquad
\operatorname{corank}M_1(\beta)\ge2^m.
\qquad}
\tag{6}
$$

For odd $q\ge45$, the bound in (5) already exceeds $q+\lfloor\sqrt{q-4}\rfloor$. Thus the full critical Wick coefficient cannot meet the current corank allowance in this family, regardless of the ranks of its other blocks.

## Localization of every coupling

Choose a basis $z,z'$ of $Z$. Write the two-form extension terms as

$$
\omega_i=\Omega_i+z\,u_i+z'\,v_i+c_i zz',
\qquad u_i,v_i\in H,
\tag{7}
$$

where $\Omega_i$ is a linear combination of (1). Expand all six vectors $u_i,v_i$ in the basis $x,y$ of $F$. Their coefficients span a subspace $T\subset U$ of dimension at most twelve.

Every subspace of dimension $r$ in a symplectic space is contained in a nondegenerate symplectic subspace of dimension at most $2r$. To see this, split off the nondegenerate part of the subspace and supply a symplectic dual for each direction in its radical. When $m\ge15$, a symplectic subspace containing $T$ can consequently be enlarged to one of dimension thirty. Write

$$
U=U_0\oplus U_1,\qquad
\dim U_0=30,\quad \dim U_1=2(m-15),
$$

as a symplectically orthogonal direct sum. Then

$$
B=B_0\oplus H_1,
\qquad
B_0=(U_0\otimes F)\oplus Z,\quad \dim B_0=62,
\qquad H_1=U_1\otimes F.
\tag{8}
$$

Every coupling in (7) lies in $\Lambda^2B_0$. The invariant forms (1) split into their $U_0$ and $U_1$ contributions, with no cross terms. Therefore

$$
\beta=\beta^{(0)}+\beta^{(1)},
\tag{9}
$$

where $\beta^{(0)}$ is a skew matrix of actual two-forms on $B_0$, and every entry of $\beta^{(1)}$ is a linear combination of the three forms (1) on $H_1$.

## A large literal common annihilator

More generally, suppose the above construction uses a symplectic $U_0$ of dimension $2k$, and put $r=m-k$. For each of the $2^r$ choices

$$
w_a\in\{e_a,f_a\},\qquad 1\le a\le r,
$$

in a Darboux basis of $U_1$, define

$$
P_{\boldsymbol w}
=\prod_{a=1}^r(w_a\otimes x)(w_a\otimes y)
\in\Lambda^{2r}H_1.
\tag{10}
$$

These are distinct nonzero exterior monomials. Each summand of each of the three invariant quadratic forms on $H_1$ contains either $w_a\otimes x$ or $w_a\otimes y$ for its corresponding index $a$. Hence it repeats a factor in (10). Consequently

$$
\boxed{\qquad
\beta^{(1)}P_{\boldsymbol w}=0
\quad\text{entrywise for every }\boldsymbol w.
\qquad}
\tag{11}
$$

This is literal exterior annihilation. No decomposition of a numerical rank matrix, genericity assertion, or primitive quotient is used.

## The odd small-body matrix

The remaining small-body space has dimension $4k+2$. Multiplication by $\beta^{(0)}$ in degree $2k$ is square and alternating:

$$
N_0:
A\otimes\Lambda^{2k}B_0
\longrightarrow
A^*\otimes\Lambda^{2k+2}B_0.
\tag{12}
$$

Indeed, identify the target with the dual source using a volume on $B_0$. The source exterior degree $2k$ is even, while the coefficient matrix is skew in its $A$ indices.

Choose $k=2^a-1$, allowing $k=0$. The source dimension in (12) is odd, since

$$
\binom{4k+2}{2k}
\equiv\binom{2k+1}{k}
\equiv1\pmod2.
\tag{13}
$$

The first congruence follows from $(1+t)^{2n}=(1+t^2)^n$ over $\mathbb F_2$. For the second, $2k+1=2^{a+1}-1$ has every binary digit equal to one, so every binomial coefficient in that row is odd. Since $\dim A=q$ is also odd, (12) has a nonzero kernel. Choose one nonzero vector $\alpha$ in that kernel.

By (9)–(11), the products

$$
\alpha P_{\boldsymbol w}
\in A\otimes\Lambda^{2k+2r}B
=A\otimes\Lambda^{2m}B
$$

all lie in the kernel of the full map (4). They are linearly independent: $\alpha$ is fixed and nonzero in the $B_0$ factor, while the $P_{\boldsymbol w}$ are independent in the complementary $H_1$ factor. Thus the more general conclusion is

$$
\boxed{\qquad
k=2^a-1,\quad
T\subset U_0,\quad \dim U_0=2k
\quad\Longrightarrow\quad
\operatorname{corank}M_1(\beta)\ge2^{m-k}.
\qquad}
\tag{14}
$$

Taking $k=15$ proves (5). If all couplings in (7) vanish, take $U_0=0$ and $k=0$; the small map is the odd scalar matrix multiplying $zz'$, proving (6).

Finally, for $m\ge22$,

$$
2^{m-15}>4m+2
>2m+1+\lfloor\sqrt{2m-3}\rfloor.
$$

The first inequality holds at the scalar endpoint $m=22$ and persists because its left side doubles when $m$ increases by one. This proves the stated failure of the critical allowance for every odd $q\ge45$. It is a scalar inequality on the full range, not an exterior-instance computation.

## Actual Tor consequence

Assume additionally that the formal net $h(t)$ has a height-three maximal-Pfaffian ideal $I$. Use exactly the module

$$
R_j=\Lambda^{2j}B,\qquad
S=\mathbb C[t_0,t_1,t_2],\qquad
t_i\cdot u=\omega_i u
$$

from the [actual Tor identity](20261027-critical-wick-three-form-tor.md#exact-corank-identity). It gives

$$
\operatorname{corank}M_1(\beta)
=\delta+\dim\operatorname{Tor}_2^S(R,S/I)_q,
\qquad 0\le\delta\le1.
$$

Therefore (5) proves the actual graded lower bound

$$
\boxed{\qquad
\dim\operatorname{Tor}_2^S(R,S/I)_q
\ge2^{m-15}-1
\qquad(m\ge15).
\qquad}
\tag{15}
$$

Without the cross couplings, the right side improves to $2^m-1$. The formal resolution can thus have very large middle homology after these genuine three-form exterior specializations.

The obstruction includes arbitrary coupling to the two added variables, rather than only the invariant direct sum. It does not address a body triple whose restriction to $H$ already leaves the three-dimensional invariant space in (2). Such a change must affect the large body itself; altering only the two-variable extension cannot repair this family.
