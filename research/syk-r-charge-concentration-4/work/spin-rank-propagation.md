# A rank-three resonance in the positive body label

Date: 2026-11-01. Status: a complete symbolic derivation, pending independent review. The fixed irreducible spin net has genuine coefficient-rank-three raw second-compound kernels on an infinite Pell family, already in the smallest positive body block. Consequently this witness cannot establish a coefficient-rank floor that grows without bound with $h$. This is a special-net obstruction, not a generic RC counterexample.

The unit [entry](../ENTRY.md) was reread in full. The full body presentation and the actual spin coefficient convention are those retained in [the positive-label rank-two theorem](positive-label-rank-two.md). That theorem is used as an established result rather than re-reviewed. All calculations below keep $n$ and the representation labels symbolic; no finite physical-parameter matrix rank is computed.

## Complete smallest positive block

Put $n=2h$, $U=\operatorname{Sym}^n\mathbb C^2$, and take the actual alternating net

$$
\Omega_*=xF-yH-zE.
\tag{1}
$$

The complete body block $M=M_{0,2}$ has critical source $M_0=V_2=\langle e^2,ef,f^2\rangle$ and target $M_2\cong V_2$. Its entire first relation is the coefficient orbit of

$$
(x+2ty+t^2z)(e+tf)^2.
$$

Thus its five generating relations are

$$
xe^2=0,\quad xef=-ye^2,\quad xf^2=-4yef-ze^2,
\quad yf^2=-zef,\quad zf^2=0.
\tag{2}
$$

The accepted invariant quadratic isomorphism is $\Delta=xz-y^2:M_0\xrightarrow{\sim}M_2$. Applying (2) once more and identifying the target by $\Delta^{-1}$ gives the following exact table.

| Multiplier | $e^2$ | $ef$ | $f^2$ |
| --- | --- | --- | --- |
| $x^2$ | $0$ | $0$ | $-4e^2$ |
| $xy$ | $0$ | $e^2$ | $-2ef$ |
| $xz$ | $0$ | $2ef$ | $0$ |
| $y^2$ | $-e^2$ | $ef$ | $-f^2$ |
| $yz$ | $-2ef$ | $f^2$ | $0$ |
| $z^2$ | $-4f^2$ | $0$ | $0$ |

For example, $xz e^2=0$, so $y^2e^2=-\Delta e^2$; the third relation then gives $x^2f^2=-4\Delta e^2$. Multiplying the third relation by $y$ and using the second and fourth gives $yz e^2=-2\Delta ef$. The remaining entries follow in the same way. No relation-free replacement of $M$ has been made.

In the physical body decomposition, this block has $(a,b,s)=(h-1,2,0)$ and is present for every $h\ge1$. Its complete symplectic multiplicity factor is retained by tensoring all the following formulas with $V_{\operatorname{Sp}_{2h+2}}(2^{h-1},1^2)$.

## Exact normalized operator

Let $\mathscr D=\Delta^{-1}\Lambda^2\Omega_*$ on $\Lambda^2U\otimes V_2$. For mixed auxiliary symbols use

$$
FH=F_1H_2+H_1F_2,\quad FE=F_1E_2+E_1F_2,
\quad HE=H_1E_2+E_1H_2,
$$

while $FF=F_1F_2$, $HH=H_1H_2$, $EE=E_1E_2$. The six actual compound coefficients, in the order of the table, are $FF,-FH,-FE,HH,HE,EE$. Therefore

$$
\begin{aligned}
\mathscr D(Ae^2+Bef+Cf^2)
={}&(-HH A-FH B-4FF C)e^2\\
&+(-2HE A+(HH-2FE)B+2FH C)ef\\
&+(-4EE A+HE B-HH C)f^2.
\end{aligned}
\tag{3}
$$

All three rows are expressions in the same auxiliary $E,F,H$. The operator is diagonal-$\operatorname{SL}_2$ equivariant.

An invariant expression is also useful. Write

$$
K_i=\tfrac12H_iH_B+E_iF_B+F_iE_B,
\qquad
K_{12}=\tfrac12H_1H_2+E_1F_2+F_1E_2.
$$

Using the spin-one identity $E_BF_B+F_BE_B=4-H_B^2/2$, table (2) gives exactly

$$
\boxed{\mathscr D=2K_{12}-(K_1K_2+K_2K_1).}
\tag{4}
$$

Equation (3), rather than an independently assumed Casimir model, fixes every normalization in (4).

## Complete multiplicity block

The auxiliary decomposition is

$$
\Lambda^2U=\bigoplus_{\substack{1\le J\le n-1\\J\text{ odd}}}V_{2J}.
$$

Consequently a diagonal total spin $T$ has multiplicity one when $T$ is odd, and multiplicity two when $T$ is even with $2\le T\le n-2$. The even endpoint spins $0,n$ have multiplicity one.

Use the highest vectors

$$
w_k=(u_1v_2-v_1u_2)^k(u_1u_2)^{n-k},
\qquad k=1,3,\ldots,n-1,
\qquad J=n-k.
$$

On $u_1=u_2=1$ put $\tau=t_1+t_2$, $\delta=t_2-t_1$; then $w_k=\delta^k$. Polynomial identities on this chart uniquely determine the homogeneous auxiliary tensors.

For an even total spin $T=J-1$ with $3\le J\le n-1$, the two highest vectors are

$$
\begin{aligned}
u&=w_{k+2}\otimes e^2,\\
v&=A\otimes e^2+B\otimes ef+C\otimes f^2,\\
A&=\left(\frac{\tau^2}{4}-\frac{\delta^2}{4(2J-1)}\right)w_k,
\qquad B=-\tau w_k,
\qquad C=w_k.
\end{aligned}
\tag{5}
$$

The second vector is the complete Clebsch–Gordan highest vector from $V_{2J}\otimes V_2$ to $V_{2J-2}$: in homogeneous notation $B=-F_{\rm tot}w_k/J$ and $A=F_{\rm tot}^2w_k/[2J(2J-1)]$. Thus there is no projection ambiguity in (5).

Set $L=(k+1)(k+2)=(n-J+1)(n-J+2)$. Direct differentiation in (3) yields

$$
\mathscr Du=a u+\mu v,
\qquad
\mathscr Dv=b u+d v,
\tag{6}
$$

where

$$
\begin{aligned}
\mu&=4L,\\
a&=n(n+4-2J)-\frac{2L(J-1)}{2J-1},\\
d&=-J^2-n-J-2-\frac{L}{2J-1},\\
b&=\frac{J(J-1)(n+J)(n+J+1)}{(2J-1)^2}.
\end{aligned}
\tag{7}
$$

Here is a short calculation of every entry. First, $EEw_{k+2}=-Lw_k$, so the $f^2$ row of $\mathscr Du$ gives $\mu=4L$. Its $e^2$ row is $-HHw_{k+2}$; subtracting $\mu A$ gives the displayed $a$, using

$$
HHw_{k+2}=n(n-2k-4)\delta^{k+2}-4L t_1t_2\delta^k.
$$

For $\mathscr Dv$, use $EE=\partial_\tau^2-\partial_\delta^2$ and

$$
HE=2n\partial_\tau-2\tau(\partial_\tau^2-\partial_\delta^2).
$$

The terms in $\tau^2\delta^{k-2}$ cancel in $-4EE A+HE B-HH C$, leaving exactly $d\delta^k$. Finally evaluate the $e^2$ row at $t_1=0,t_2=1$. At that point $A=(J-1)/[2(2J-1)]$, $FFw_k=0$, and $FH B=-n(J-1)$. Subtracting $dA$ gives $b$ in (7). Equivariance and the two-dimensional highest space then determine the full block (6).

Expanding these rational expressions gives the simple invariants

$$
\boxed{
\begin{aligned}
\operatorname{tr}\mathscr D_T&=-2\bigl(J^2-J+2\bigr),\\
\det\mathscr D_T&=-n(n+2)\bigl(n(n+2)+4-2J(J-1)\bigr).
\end{aligned}}
\tag{8}
$$

The factorization was also simplified symbolically with formal variables $n,J$; no parameter instance was substituted.

For completeness, the odd total-spin highest vector is

$$
-\tfrac12\tau w_k\otimes e^2+w_k\otimes ef,
\qquad T=J.
$$

Substitution in (3) gives eigenvalue $n(n+2)$. The even endpoints $T=0$ and $T=n$ have eigenvalues $-[n(n+2)+4]$ and $-n(n-2)$, respectively. Thus for $n\ge4$ the only zero eigenvalues of the full block arise from the determinant condition in (8).

## Infinite exact rank-three family

With $n=2h$ and $T=J-1$, the interior determinant vanishes exactly when

$$
\boxed{T(T+1)=2h(h+1)+2,\qquad T\text{ even}.}
\tag{9}
$$

Writing $q=2h+1$ and $x=2T+1$ converts this to

$$
x^2-2q^2=7,
\qquad x\equiv1\pmod4,
\qquad q\text{ odd}.
$$

An infinite admissible family is

$$
\boxed{
x_m+q_m\sqrt2=(13+9\sqrt2)(17+12\sqrt2)^m,
\quad
h_m=\frac{q_m-1}{2},
\quad T_m=\frac{x_m-1}{2},
\quad m\ge0.}
\tag{10}
$$

The norm is seven. The recurrence preserves $x_m\equiv1\pmod4$ and odd $q_m$, so $T_m$ is even. Both coordinates grow, and $h_m\ge4$. The interior bound is uniform: for $h\ge4$,

$$
2h(h+1)+2\le(2h-2)(2h-1),
$$

since the difference is $2h(h-4)$. Equation (9) therefore gives $T\le2h-2=n-2$, as required. Also $T\ge2$, so both components in (5) exist.

At such a parameter, $\mu\ne0$ and the explicit highest kernel tensor is

$$
\boxed{a_*=v-\frac d\mu u.}
\tag{11}
$$

Its three auxiliary coefficients have distinct weights. The $f^2$ coefficient is $w_k\ne0$, the $ef$ coefficient is $-\tau w_k\ne0$, and the $e^2$ coefficient contains $\tfrac14\tau^2w_k$ plus a multiple of $\delta^2w_k$. The latter is nonzero because these two polynomials are independent for the present $J\ge3$. Hence all three coefficients are independent, and

$$
\boxed{\operatorname{rank}_{\rm coefficient}a_*=3.}
\tag{12}
$$

Equation (11) generates a genuine diagonal $V_{2T}$ raw-kernel summand. Tensoring with any nonzero vector of the complete physical symplectic multiplicity factor produces an actual exterior-body raw tensor of the same coefficient rank. This family is consistent with the completed rank-two exclusion and shows that its floor of three is attained at the fixed spin witness for infinitely many $h$.

## Consequence for propagation

The highest-vector propagation strategy must retain cancellation between adjacent auxiliary spins. Here the kernel combines auxiliary spins $J-2=T-1$ and $J=T+1$, and its two-component cancellation is exactly the singular block (6). Each coefficient is an actual element of the complete $M_{0,2}$ quotient.

Thus neither nonvanishing individual auxiliary raising coefficients nor the highest-weight Clebsch–Gordan support band alone can imply a growing coefficient-rank bound for this fixed witness. The surviving three coefficients occur on an infinite family with unbounded $h$.

This calculation does not show a rank-three source on a generic ternary net. A deformation of the actual net, a different equivariant witness, or an argument using the eta cycle condition can still remove the displayed special-net kernel. No eta boundary, incoming image, spectator, or higher-compound conclusion follows merely from (11), and generic RC remains unresolved.
