# The partial Vandermonde target gauge and its exact residue

Date: 2026-10-28. Status: the coefficient, permutation, and residue formulas below are proved; independent review pending. They describe the actual target gauge. They do not establish a new kernel-preserving connection or determinant nonvanishing.

The gauge changes the target permutation action to the exterior action. Its derivative and unreflected exchange terms also change, and neither change may be omitted. The transformed operator has explicit occupation-dependent rational coefficients, including off-diagonal poles at collisions not involving the derivative index. This is a meromorphic change of gauge; no claim about intrinsic irregularity is made.

## Convention and permutation identity

Put $r=p-1$, $N=3p-1$, $c=1/(2p)$, and

$$
W=(T_N)_r,\qquad E=\Lambda^r\mathbb C^N.
$$

Write $e_J$ for the squarefree Boolean basis of $W$, and $\varepsilon_J$ for the exterior basis ordered increasingly by the indices in $J$. For a permutation $s$ let $T_s e_J=e_{sJ}$, and write

$$
\rho_s\varepsilon_J=\chi(s,J)\varepsilon_{sJ}
$$

for the exterior permutation, including its ordering sign. For a transposition $s=(i,j)$, $\chi(s,J)=1$ if neither site is occupied, $\chi(s,J)=-1$ if both are occupied, and if exactly one is occupied then

$$
\chi(s,J)=(-1)^{\#\{\ell\in J:\min(i,j)<\ell<\max(i,j)\}}.
$$

Fix

$$
\Delta_J(a)=\prod_{\substack{u<v\\u,v\in J}}(a_u-a_v),
\qquad U(a)e_J=\Delta_J(a)\varepsilon_J.
\tag{1}
$$

The map $U$ is invertible on the distinct-site locus. In compatible ordered bases,

$$
\det U=\Delta_{[N]}^{\binom{N-2}{r-2}},
$$

where the exponent is zero for $r=1$.

Let $s^{\mathrm{pol}}$ act only on the parameters. The Vandermonde ordering sign gives

$$
\boxed{
U(sa)T_s=\rho_sU(a),\qquad
U(a)T_sU(sa)^{-1}=\rho_s.
}
\tag{2}
$$

Thus $U$ converts the full diagonal group action $T_ss^{\mathrm{pol}}$ into $\rho_ss^{\mathrm{pol}}$. This identity concerns the reflected term; the unreflected term is different.

Define

$$
R_s(a)=U(a)T_sU(a)^{-1},\qquad
q_s(a)=U(sa)U(a)^{-1}.
$$

The second operator is diagonal in $\varepsilon_J$, and (2) gives

$$
R_s=\rho_sq_s,\qquad q_s(J)=\frac{\Delta_J(sa)}{\Delta_J(a)}.
\tag{3}
$$

For $s=(i,j)$ its three occupation cases are

$$
q_s(J)=
\begin{cases}
1,&i,j\notin J,\\
-1,&i,j\in J,\\
\displaystyle\prod_{\ell\in J\setminus\{i\}}
\frac{a_j-a_\ell}{a_i-a_\ell},&i\in J,\ j\notin J,
\end{cases}
\tag{4}
$$

with the reversed expression when only $j$ is occupied. In particular, on the doubly occupied subspace $R_s=+I$, whereas $\rho_s=-I$.

## Exact transformed Dunkl operator

Let $N_i\varepsilon_J=\mathbf1_{i\in J}\varepsilon_J$. Differentiating the gauge gives

$$
A_i:=(\partial_{a_i}U)U^{-1}
=\sum_{j\ne i}\frac{N_iN_j}{a_i-a_j}.
\tag{5}
$$

The standard Boolean-target operator is

$$
\mathsf D_i^W
=\partial_{a_i}-c\sum_{j\ne i}
T_{ij}\frac{1-s_{ij}^{\mathrm{pol}}}{a_i-a_j}.
$$

Conjugating every term, including the parameter permutation, proves

$$
\boxed{
\widehat{\mathsf D}_i
:=U\mathsf D_i^WU^{-1}
=\partial_{a_i}-A_i
-c\sum_{j\ne i}
\frac{R_{ij}(a)-\rho_{ij}s_{ij}^{\mathrm{pol}}}{a_i-a_j}.
}
\tag{6}
$$

For a target section $f=\sum_J f_J(a)\varepsilon_J$, the complete component formula is

$$
\boxed{
\begin{aligned}
(\widehat{\mathsf D}_if)_J
={}&\partial_{a_i}f_J
-\mathbf1_{i\in J}\sum_{j\in J\setminus\{i\}}
\frac{f_J}{a_i-a_j}\\
&-c\sum_{j\ne i}\frac1{a_i-a_j}
\left(
\frac{\Delta_J(a)}{\Delta_{s_{ij}J}(a)}f_{s_{ij}J}(a)
-\chi(s_{ij},s_{ij}J)f_{s_{ij}J}(s_{ij}a)
\right).
\end{aligned}
}
\tag{7}
$$

For a pair with neither site occupied, its last-line term is the usual difference $-c(f_J(a)-f_J(sa))/(a_i-a_j)$. When both are occupied it is $-c(f_J(a)+f_J(sa))/(a_i-a_j)$, accompanied by the gauge derivative $-f_J/(a_i-a_j)$ in the first line. With one occupied site the rational Vandermonde ratio in (7) is essential.

## Comparison with the canonical exterior operator

The canonical exterior standard operator at parameter $\kappa$ is

$$
\mathsf D_i^{E,\kappa}
=\partial_{a_i}-\kappa\sum_{j\ne i}
\rho_{ij}\frac{1-s_{ij}^{\mathrm{pol}}}{a_i-a_j}.
$$

Direct comparison with (6) gives

$$
\widehat{\mathsf D}_i-\mathsf D_i^{E,\kappa}
=-A_i-\sum_{j\ne i}\frac{cR_{ij}-\kappa\rho_{ij}}{a_i-a_j}
+(c-\kappa)\sum_{j\ne i}
\frac{\rho_{ij}s_{ij}^{\mathrm{pol}}}{a_i-a_j}.
\tag{8}
$$

Therefore the finite permutation coefficients agree only for $\kappa=c$. At that parameter the difference is the specified zeroth-order rational matrix

$$
\boxed{
\Omega_i:=\widehat{\mathsf D}_i-\mathsf D_i^{E,c}
=-\sum_{j\ne i}\frac{N_iN_j}{a_i-a_j}
-c\sum_{j\ne i}\frac{R_{ij}-\rho_{ij}}{a_i-a_j}.
}
\tag{9}
$$

For $p=2$ the target degree is $r=1$, all $\Delta_J=1$, and the gauge is trivial. For $p\ge3$, the doubly occupied diagonal part at its own pair has coefficient $-(1+2c)$. The additional off-diagonal coefficients are computed next. Changing the exterior sign on doubly occupied pairs alone does not give an ordinary scalar shift of the Dunkl parameter.

## Full residue at a generic pair collision

Fix $u<v$ and put $\delta=a_u-a_v$. Work at a generic point of the collision hyperplane, with $a_u=a_v=a$ and all remaining weights distinct from one another and from $a$. Let $\operatorname{Res}_{uv}\Omega_i$ mean the coefficient of $\delta^{-1}$ in the rational matrix $\Omega_i$.

Every residue kills a source basis vector $\varepsilon_J$ unless $u,v\in J$. For such a $J$, put

$$
K=J\setminus\{u,v\},\qquad
J_u(k)=(J\setminus\{u\})\cup\{k\},\qquad
J_v(k)=(J\setminus\{v\})\cup\{k\},
$$

and for $k\notin J$ define the actual coefficient

$$
\Gamma_{J;k}^{uv}
=\prod_{\ell\in K}\frac{a_k-a_\ell}{a-a_\ell}.
\tag{10}
$$

An empty product is one. The complete residues are

$$
\boxed{
\begin{aligned}
\operatorname{Res}_{uv}\Omega_u\,\varepsilon_J
={}&-(1+2c)\varepsilon_J
+c\sum_{k\notin J}\chi((u,k),J)\Gamma_{J;k}^{uv}
\varepsilon_{J_u(k)},\\
\operatorname{Res}_{uv}\Omega_v\,\varepsilon_J
={}&+(1+2c)\varepsilon_J
-c\sum_{k\notin J}\chi((v,k),J)\Gamma_{J;k}^{uv}
\varepsilon_{J_v(k)},\\
\operatorname{Res}_{uv}\Omega_k\,\varepsilon_J
={}&-c\chi((u,k),J)\Gamma_{J;k}^{uv}\varepsilon_{J_u(k)}
+c\chi((v,k),J)\Gamma_{J;k}^{uv}\varepsilon_{J_v(k)}
\quad(k\notin J).
\end{aligned}
}
\tag{11}
$$

For an index $i\in J\setminus\{u,v\}$ the residue is zero. These formulas cover every source column and derivative index.

To derive the off-diagonal terms, the only unreflected exchanges that can have a pole are those replacing one of the two occupied collision sites by an unoccupied site. Formula (4) gives

$$
\operatorname{Res}_{uv}R_{(u,k)}\varepsilon_J
=\chi((u,k),J)(a_k-a)\Gamma_{J;k}^{uv}\varepsilon_{J_u(k)},
$$

$$
\operatorname{Res}_{uv}R_{(v,k)}\varepsilon_J
=-\chi((v,k),J)(a_k-a)\Gamma_{J;k}^{uv}\varepsilon_{J_v(k)}.
$$

Insert the denominator $a_i-a_j$ belonging to each term in (9). The two signs in these equations, together with the derivative residue in (5), give (11).

In particular, for $k\notin J$ the two distinct output basis vectors in the last line of (11) have nonzero generic coefficients. Thus the transformed derivative with index $k$ acquires a pole at $a_u=a_v$ even when $k\ne u,v$. The canonical exterior operator with derivative index $k$ has no denominator for this collision. The extra terms cannot be represented only by a diagonal occupation shift at the derivative's own pair.

All poles in (9) are simple at a generic single collision. This local statement does not describe intersections of several collision divisors.

## The preserved polynomial lattice

The rational formula (6) naturally acts on the lattice

$$
\mathscr L
=U\bigl(\mathbb C[a]\otimes W\bigr)
=\bigoplus_{|J|=r}\Delta_J(a)\mathbb C[a]\,\varepsilon_J.
\tag{12}
$$

It preserves this lattice because it is the exact conjugate of the polynomial standard-module action. The diagonal exterior group action preserves it by (2). In particular,

$$
\widehat{\mathsf D}_i\bigl(\Delta_J\varepsilon_J\bigr)=0,
$$

since the ungauged constant basis vector $e_J$ is killed by every $\mathsf D_i^W$. Apparent poles in (6) cancel on the lattice (12); replacing that lattice by the full polynomial exterior module changes the problem. The canonical exterior operator is related to this transported action by the full correction (9), not just by the exterior ordering sign.

## Comparison for the actual multiplication map

Let $B^g=UB$. With the accepted source standard Dunkl operator unchanged, the exact defect transforms as

$$
\boxed{
\widehat{\mathsf D}_iB^g-B^g\mathsf D_i^V
=U\mathcal E_i.
}
\tag{13}
$$

Using the canonical exterior operator instead gives

$$
\mathsf D_i^{E,c}B^g-B^g\mathsf D_i^V
=U\mathcal E_i-\Omega_iB^g.
\tag{14}
$$

On the actual kernel, the last term vanishes and the same transported defect remains. Thus this target gauge, with its exact transformed connection or the canonical exterior connection, has not supplied a new source-kernel preservation identity. The source/target closure implications are treated separately in [gaudin-gauge-kernel.md](gaudin-gauge-kernel.md).

The formulas here establish the complete coefficient comparison and residues. They do not prove $\mathcal E_i\mathcal K=0$, and the determinant scalar remains unresolved. No finite physical instance, numerical rank, or forbidden replacement witness is used. The result record and repository commit are untouched.
